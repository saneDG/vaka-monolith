from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
from ..models.henkilo import Henkilo, HenkilostoRyhma
from ..schemas.henkilo import HenkilostoCreate, HenkilostoUpdate, CurrentUser
from ..core.security import get_password_hash, verify_password
from ..core.audit import log_audit_event

def get_henkilo(db: Session, henkilo_id: int) -> Optional[Henkilo]:
    return db.query(Henkilo).filter(Henkilo.id == henkilo_id, Henkilo.aktiivinen == True).first()

def get_henkilo_by_email(db: Session, email: str) -> Optional[Henkilo]:
    return db.query(Henkilo).filter(Henkilo.email == email, Henkilo.aktiivinen == True).first()

def get_henkilosto(db: Session, skip: int = 0, limit: int = 100) -> List[Henkilo]:
    return db.query(Henkilo).filter(Henkilo.aktiivinen == True).offset(skip).limit(limit).all()

def create_henkilo(db: Session, henkilo: HenkilostoCreate, current_user_id: int) -> Henkilo:
    # Create staff record
    hashed_password = get_password_hash(henkilo.salasana)
    db_henkilo = Henkilo(
        nimi=henkilo.nimi,
        rooli=henkilo.rooli,
        email=henkilo.email,
        salasana_hash=hashed_password
    )
    db.add(db_henkilo)
    db.flush()  # Get the ID without committing
    
    # Create group assignments
    for ryhma in henkilo.ryhmat:
        db_ryhma = HenkilostoRyhma(
            henkilosto_id=db_henkilo.id,
            ryhma=ryhma
        )
        db.add(db_ryhma)
    
    db.commit()
    db.refresh(db_henkilo)
    
    # Log audit event
    log_audit_event(
        db=db,
        user_id=current_user_id,
        action="CREATE",
        table="henkilosto",
        target_id=db_henkilo.id,
        new_values={
            "nimi": henkilo.nimi,
            "rooli": henkilo.rooli.value,
            "email": henkilo.email,
            "ryhmat": henkilo.ryhmat
        }
    )
    
    return db_henkilo

def update_henkilo(db: Session, henkilo_id: int, henkilo_update: HenkilostoUpdate, current_user_id: int) -> Optional[Henkilo]:
    db_henkilo = get_henkilo(db, henkilo_id)
    if not db_henkilo:
        return None
    
    # Store old values for audit
    old_ryhmat = [r.ryhma for r in db_henkilo.ryhmat]
    old_values = {
        "nimi": db_henkilo.nimi,
        "rooli": db_henkilo.rooli.value,
        "email": db_henkilo.email,
        "ryhmat": old_ryhmat
    }
    
    # Update basic fields
    update_data = henkilo_update.dict(exclude_unset=True, exclude={"ryhmat"})
    for field, value in update_data.items():
        setattr(db_henkilo, field, value)
    
    # Update group assignments if provided
    if henkilo_update.ryhmat is not None:
        # Remove existing group assignments
        db.query(HenkilostoRyhma).filter(HenkilostoRyhma.henkilosto_id == henkilo_id).delete()
        
        # Add new group assignments
        for ryhma in henkilo_update.ryhmat:
            db_ryhma = HenkilostoRyhma(
                henkilosto_id=henkilo_id,
                ryhma=ryhma
            )
            db.add(db_ryhma)
    
    db_henkilo.paivitetty = datetime.utcnow()
    db.commit()
    db.refresh(db_henkilo)
    
    # Log audit event
    new_values = update_data.copy()
    if henkilo_update.ryhmat is not None:
        new_values["ryhmat"] = henkilo_update.ryhmat
    
    log_audit_event(
        db=db,
        user_id=current_user_id,
        action="UPDATE",
        table="henkilosto",
        target_id=henkilo_id,
        old_values=old_values,
        new_values=new_values
    )
    
    return db_henkilo

def authenticate_user(db: Session, email: str, password: str) -> Optional[Henkilo]:
    user = get_henkilo_by_email(db, email)
    if not user:
        return None
    if not verify_password(password, user.salasana_hash):
        return None
    return user

def get_current_user_info(db: Session, user_id: int) -> Optional[CurrentUser]:
    user = get_henkilo(db, user_id)
    if not user:
        return None
    
    ryhmat = [r.ryhma for r in user.ryhmat]
    
    return CurrentUser(
        id=user.id,
        nimi=user.nimi,
        rooli=user.rooli,
        email=user.email,
        ryhmat=ryhmat
    )

def get_henkilosto_by_ryhma(db: Session, ryhma: str) -> List[Henkilo]:
    return db.query(Henkilo).join(HenkilostoRyhma).filter(
        HenkilostoRyhma.ryhma == ryhma,
        Henkilo.aktiivinen == True
    ).all()

def deactivate_henkilo(db: Session, henkilo_id: int, current_user_id: int) -> bool:
    db_henkilo = get_henkilo(db, henkilo_id)
    if not db_henkilo:
        return False
    
    db_henkilo.aktiivinen = False
    db_henkilo.paivitetty = datetime.utcnow()
    db.commit()
    
    # Log audit event
    log_audit_event(
        db=db,
        user_id=current_user_id,
        action="DEACTIVATE",
        table="henkilosto",
        target_id=henkilo_id
    )
    
    return True