from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
from ..models.lapsi import Lapsi, Vanhempi
from ..schemas.lapsi import LapsiCreate, LapsiUpdate
from ..core.audit import log_audit_event

def get_lapsi(db: Session, lapsi_id: int) -> Optional[Lapsi]:
    return db.query(Lapsi).filter(Lapsi.id == lapsi_id, Lapsi.poistettu == False).first()

def get_lapset(db: Session, skip: int = 0, limit: int = 100, ryhma: Optional[str] = None) -> List[Lapsi]:
    query = db.query(Lapsi).filter(Lapsi.poistettu == False)
    if ryhma:
        query = query.filter(Lapsi.ryhma == ryhma)
    return query.offset(skip).limit(limit).all()

def create_lapsi(db: Session, lapsi: LapsiCreate, current_user_id: int) -> Lapsi:
    # Create child record
    db_lapsi = Lapsi(
        etunimi=lapsi.etunimi,
        sukunimi=lapsi.sukunimi,
        syntymaika=lapsi.syntymaika,
        ryhma=lapsi.ryhma,
        erityistarpeet=lapsi.erityistarpeet,
        allergiat=lapsi.allergiat
    )
    db.add(db_lapsi)
    db.flush()  # Get the ID without committing
    
    # Create parent records
    for vanhempi_data in lapsi.vanhemmat:
        db_vanhempi = Vanhempi(
            lapsi_id=db_lapsi.id,
            nimi=vanhempi_data.nimi,
            puhelin=vanhempi_data.puhelin,
            email=vanhempi_data.email,
            jarjestys=vanhempi_data.jarjestys
        )
        db.add(db_vanhempi)
    
    db.commit()
    db.refresh(db_lapsi)
    
    # Log audit event
    log_audit_event(
        db=db,
        user_id=current_user_id,
        action="CREATE",
        table="lapset",
        target_id=db_lapsi.id,
        new_values={
            "etunimi": lapsi.etunimi,
            "sukunimi": lapsi.sukunimi,
            "ryhma": lapsi.ryhma
        }
    )
    
    return db_lapsi

def update_lapsi(db: Session, lapsi_id: int, lapsi_update: LapsiUpdate, current_user_id: int) -> Optional[Lapsi]:
    db_lapsi = get_lapsi(db, lapsi_id)
    if not db_lapsi:
        return None
    
    # Store old values for audit
    old_values = {
        "etunimi": db_lapsi.etunimi,
        "sukunimi": db_lapsi.sukunimi,
        "ryhma": db_lapsi.ryhma
    }
    
    # Update fields
    update_data = lapsi_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_lapsi, field, value)
    
    db_lapsi.paivitetty = datetime.utcnow()
    db.commit()
    db.refresh(db_lapsi)
    
    # Log audit event
    log_audit_event(
        db=db,
        user_id=current_user_id,
        action="UPDATE",
        table="lapset",
        target_id=lapsi_id,
        old_values=old_values,
        new_values=update_data
    )
    
    return db_lapsi

def soft_delete_lapsi(db: Session, lapsi_id: int, current_user_id: int) -> bool:
    db_lapsi = get_lapsi(db, lapsi_id)
    if not db_lapsi:
        return False
    
    db_lapsi.poistettu = True
    db_lapsi.poistettu_aika = datetime.utcnow()
    db.commit()
    
    # Log audit event
    log_audit_event(
        db=db,
        user_id=current_user_id,
        action="SOFT_DELETE",
        table="lapset",
        target_id=lapsi_id
    )
    
    return True

def gdpr_delete_lapsi(db: Session, lapsi_id: int, current_user_id: int) -> bool:
    """Permanently delete all child data for GDPR compliance"""
    db_lapsi = db.query(Lapsi).filter(Lapsi.id == lapsi_id).first()
    if not db_lapsi:
        return False
    
    # Log before deletion
    log_audit_event(
        db=db,
        user_id=current_user_id,
        action="GDPR_DELETE",
        table="lapset",
        target_id=lapsi_id,
        old_values={
            "etunimi": db_lapsi.etunimi,
            "sukunimi": db_lapsi.sukunimi
        }
    )
    
    # Delete all related records (cascade will handle most)
    db.delete(db_lapsi)
    db.commit()
    
    return True

def search_lapset(db: Session, query: str, ryhma: Optional[str] = None) -> List[Lapsi]:
    search_query = db.query(Lapsi).filter(Lapsi.poistettu == False)
    
    if query:
        search_term = f"%{query}%"
        search_query = search_query.filter(
            (Lapsi.etunimi.ilike(search_term)) |
            (Lapsi.sukunimi.ilike(search_term))
        )
    
    if ryhma:
        search_query = search_query.filter(Lapsi.ryhma == ryhma)
    
    return search_query.all()