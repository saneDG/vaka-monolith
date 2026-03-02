from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from ...core.database import get_db
from ...core.security import verify_token
from ...schemas.henkilo import Henkilo, HenkilostoCreate, HenkilostoUpdate, HenkilostoList, CurrentUser
from ...services import henkilo_service
from ...models.henkilo import HenkilostoRooli

router = APIRouter(prefix="/api/henkilosto", tags=["henkilosto"])

def get_current_user(token: str = Depends(verify_token), db: Session = Depends(get_db)) -> CurrentUser:
    user_id = token.get("sub")
    if not user_id:
        raise HTTPException(status_code=401, detail="Invalid token")
    
    user = henkilo_service.get_current_user_info(db, int(user_id))
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    
    return user

@router.get("/", response_model=List[HenkilostoList])
def get_henkilosto(
    skip: int = 0,
    limit: int = 100,
    current_user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Only directors can see all staff
    if current_user.rooli != HenkilostoRooli.JOHTAJA:
        raise HTTPException(status_code=403, detail="Only directors can view all staff")
    
    henkilosto = henkilo_service.get_henkilosto(db, skip=skip, limit=limit)
    
    # Convert to list format with group names
    result = []
    for henkilo in henkilosto:
        ryhmat = [r.ryhma for r in henkilo.ryhmat]
        result.append(HenkilostoList(
            id=henkilo.id,
            nimi=henkilo.nimi,
            rooli=henkilo.rooli,
            email=henkilo.email,
            aktiivinen=henkilo.aktiivinen,
            ryhmat=ryhmat
        ))
    
    return result

@router.get("/{henkilo_id}", response_model=Henkilo)
def get_henkilo(
    henkilo_id: int,
    current_user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Users can view their own profile, directors can view all
    if current_user.id != henkilo_id and current_user.rooli != HenkilostoRooli.JOHTAJA:
        raise HTTPException(status_code=403, detail="Access denied")
    
    henkilo = henkilo_service.get_henkilo(db, henkilo_id)
    if not henkilo:
        raise HTTPException(status_code=404, detail="Staff member not found")
    
    return henkilo

@router.post("/", response_model=Henkilo, status_code=status.HTTP_201_CREATED)
def create_henkilo(
    henkilo: HenkilostoCreate,
    current_user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Only directors can create staff
    if current_user.rooli != HenkilostoRooli.JOHTAJA:
        raise HTTPException(status_code=403, detail="Only directors can create staff")
    
    # Check if email already exists
    existing = henkilo_service.get_henkilo_by_email(db, henkilo.email)
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    return henkilo_service.create_henkilo(db, henkilo, current_user.id)

@router.put("/{henkilo_id}", response_model=Henkilo)
def update_henkilo(
    henkilo_id: int,
    henkilo_update: HenkilostoUpdate,
    current_user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Users can update their own basic info, directors can update all
    if current_user.id != henkilo_id and current_user.rooli != HenkilostoRooli.JOHTAJA:
        raise HTTPException(status_code=403, detail="Access denied")
    
    # Non-directors cannot change role or group assignments
    if current_user.rooli != HenkilostoRooli.JOHTAJA:
        if henkilo_update.rooli is not None or henkilo_update.ryhmat is not None:
            raise HTTPException(status_code=403, detail="Cannot change role or group assignments")
    
    updated_henkilo = henkilo_service.update_henkilo(db, henkilo_id, henkilo_update, current_user.id)
    if not updated_henkilo:
        raise HTTPException(status_code=404, detail="Staff member not found")
    
    return updated_henkilo

@router.delete("/{henkilo_id}")
def deactivate_henkilo(
    henkilo_id: int,
    current_user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Only directors can deactivate staff
    if current_user.rooli != HenkilostoRooli.JOHTAJA:
        raise HTTPException(status_code=403, detail="Only directors can deactivate staff")
    
    # Cannot deactivate self
    if current_user.id == henkilo_id:
        raise HTTPException(status_code=400, detail="Cannot deactivate yourself")
    
    success = henkilo_service.deactivate_henkilo(db, henkilo_id, current_user.id)
    if not success:
        raise HTTPException(status_code=404, detail="Staff member not found")
    
    return {"message": "Staff member deactivated"}

@router.get("/ryhma/{ryhma}", response_model=List[HenkilostoList])
def get_henkilosto_by_ryhma(
    ryhma: str,
    current_user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Role-based access
    if current_user.rooli == HenkilostoRooli.OPETTAJA:
        if ryhma not in current_user.ryhmat:
            raise HTTPException(status_code=403, detail="Access denied to this group")
    
    henkilosto = henkilo_service.get_henkilosto_by_ryhma(db, ryhma)
    
    # Convert to list format
    result = []
    for henkilo in henkilosto:
        ryhmat = [r.ryhma for r in henkilo.ryhmat]
        result.append(HenkilostoList(
            id=henkilo.id,
            nimi=henkilo.nimi,
            rooli=henkilo.rooli,
            email=henkilo.email,
            aktiivinen=henkilo.aktiivinen,
            ryhmat=ryhmat
        ))
    
    return result