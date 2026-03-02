from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
from ..models.vasu import VasuSuunnitelma
from ..models.lapsi import Lapsi
from ..schemas.vasu import VasuSuunnitelmaCreate, VasuSuunnitelmaUpdate
from ..core.audit import log_audit_event

def get_vasu(db: Session, vasu_id: int) -> Optional[VasuSuunnitelma]:
    return db.query(VasuSuunnitelma).filter(VasuSuunnitelma.id == vasu_id).first()

def get_vasu_by_lapsi(db: Session, lapsi_id: int) -> Optional[VasuSuunnitelma]:
    # Get the latest VASU plan for the child
    return db.query(VasuSuunnitelma).filter(
        VasuSuunnitelma.lapsi_id == lapsi_id
    ).order_by(VasuSuunnitelma.versio.desc()).first()

def get_all_vasu_by_lapsi(db: Session, lapsi_id: int) -> List[VasuSuunnitelma]:
    return db.query(VasuSuunnitelma).filter(
        VasuSuunnitelma.lapsi_id == lapsi_id
    ).order_by(VasuSuunnitelma.versio.desc()).all()

def create_vasu(db: Session, vasu: VasuSuunnitelmaCreate, current_user_id: int) -> Optional[VasuSuunnitelma]:
    # Check if child exists and is not deleted
    lapsi = db.query(Lapsi).filter(Lapsi.id == vasu.lapsi_id, Lapsi.poistettu == False).first()
    if not lapsi:
        return None
    
    # Get the next version number
    latest_vasu = get_vasu_by_lapsi(db, vasu.lapsi_id)
    next_version = (latest_vasu.versio + 1) if latest_vasu else 1
    
    # Create VASU plan
    db_vasu = VasuSuunnitelma(
        lapsi_id=vasu.lapsi_id,
        kehitystavoitteet=vasu.kehitystavoitteet,
        tuen_tarve=vasu.tuen_tarve,
        arviointi=vasu.arviointi,
        luoja_id=current_user_id,
        versio=next_version
    )
    db.add(db_vasu)
    db.commit()
    db.refresh(db_vasu)
    
    # Log audit event
    log_audit_event(
        db=db,
        user_id=current_user_id,
        action="CREATE",
        table="vasu_suunnitelmat",
        target_id=db_vasu.id,
        new_values={
            "lapsi_id": vasu.lapsi_id,
            "lapsi_nimi": f"{lapsi.etunimi} {lapsi.sukunimi}",
            "versio": next_version
        }
    )
    
    return db_vasu

def update_vasu(db: Session, vasu_id: int, vasu_update: VasuSuunnitelmaUpdate, current_user_id: int) -> Optional[VasuSuunnitelma]:
    db_vasu = get_vasu(db, vasu_id)
    if not db_vasu:
        return None
    
    # Store old values for audit
    old_values = {
        "kehitystavoitteet": db_vasu.kehitystavoitteet,
        "tuen_tarve": db_vasu.tuen_tarve,
        "arviointi": db_vasu.arviointi
    }
    
    # Update fields
    update_data = vasu_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_vasu, field, value)
    
    db_vasu.paivitetty = datetime.utcnow()
    db.commit()
    db.refresh(db_vasu)
    
    # Log audit event
    log_audit_event(
        db=db,
        user_id=current_user_id,
        action="UPDATE",
        table="vasu_suunnitelmat",
        target_id=vasu_id,
        old_values=old_values,
        new_values=update_data
    )
    
    return db_vasu

def get_vasus_by_teacher(db: Session, teacher_id: int, ryhmat: List[str]) -> List[VasuSuunnitelma]:
    """Get all VASU plans for children in teacher's groups"""
    return db.query(VasuSuunnitelma).join(Lapsi).filter(
        Lapsi.ryhma.in_(ryhmat),
        Lapsi.poistettu == False
    ).order_by(VasuSuunnitelma.paivitetty.desc()).all()

def get_all_vasus(db: Session, skip: int = 0, limit: int = 100) -> List[VasuSuunnitelma]:
    """Get all VASU plans (for directors)"""
    return db.query(VasuSuunnitelma).join(Lapsi).filter(
        Lapsi.poistettu == False
    ).order_by(VasuSuunnitelma.paivitetty.desc()).offset(skip).limit(limit).all()

def delete_vasu(db: Session, vasu_id: int, current_user_id: int) -> bool:
    db_vasu = get_vasu(db, vasu_id)
    if not db_vasu:
        return False
    
    # Log before deletion
    log_audit_event(
        db=db,
        user_id=current_user_id,
        action="DELETE",
        table="vasu_suunnitelmat",
        target_id=vasu_id,
        old_values={
            "lapsi_id": db_vasu.lapsi_id,
            "versio": db_vasu.versio
        }
    )
    
    db.delete(db_vasu)
    db.commit()
    
    return True