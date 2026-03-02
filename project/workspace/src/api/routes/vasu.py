from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from ...core.database import get_db
from ...core.security import verify_token
from ...schemas.vasu import VasuSuunnitelma, VasuSuunnitelmaCreate, VasuSuunnitelmaUpdate, VasuSuunnitelmaWithDetails
from ...schemas.henkilo import CurrentUser
from ...services import vasu_service, henkilo_service, lapsi_service
from ...models.henkilo import HenkilostoRooli

router = APIRouter(prefix="/api/vasu", tags=["vasu"])

def get_current_user(token: str = Depends(verify_token), db: Session = Depends(get_db)) -> CurrentUser:
    user_id = token.get("sub")
    if not user_id:
        raise HTTPException(status_code=401, detail="Invalid token")
    
    user = henkilo_service.get_current_user_info(db, int(user_id))
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    
    return user

@router.get("/", response_model=List[VasuSuunnitelma])
def get_vasus(
    skip: int = 0,
    limit: int = 100,
    current_user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Role-based access
    if current_user.rooli == HenkilostoRooli.JOHTAJA:
        # Directors can see all VASU plans
        return vasu_service.get_all_vasus(db, skip=skip, limit=limit)
    elif current_user.rooli in [HenkilostoRooli.OPETTAJA, HenkilostoRooli.SOSIONOMI]:
        # Teachers can see VASU plans for children in their groups
        return vasu_service.get_vasus_by_teacher(db, current_user.id, current_user.ryhmat)
    else:
        raise HTTPException(status_code=403, detail="Insufficient permissions")

@router.get("/{vasu_id}", response_model=VasuSuunnitelma)
def get_vasu(
    vasu_id: int,
    current_user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    vasu = vasu_service.get_vasu(db, vasu_id)
    if not vasu:
        raise HTTPException(status_code=404, detail="VASU plan not found")
    
    # Check access permissions
    if current_user.rooli == HenkilostoRooli.OPETTAJA:
        # Get the child to check group access
        lapsi = lapsi_service.get_lapsi(db, vasu.lapsi_id)
        if not lapsi or lapsi.ryhma not in current_user.ryhmat:
            raise HTTPException(status_code=403, detail="Access denied to this VASU plan")
    
    return vasu

@router.get("/lapsi/{lapsi_id}", response_model=VasuSuunnitelma)
def get_vasu_by_lapsi(
    lapsi_id: int,
    current_user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Check if child exists and user has access
    lapsi = lapsi_service.get_lapsi(db, lapsi_id)
    if not lapsi:
        raise HTTPException(status_code=404, detail="Child not found")
    
    # Role-based access
    if current_user.rooli == HenkilostoRooli.OPETTAJA:
        if lapsi.ryhma not in current_user.ryhmat:
            raise HTTPException(status_code=403, detail="Access denied to this child")
    
    vasu = vasu_service.get_vasu_by_lapsi(db, lapsi_id)
    if not vasu:
        raise HTTPException(status_code=404, detail="VASU plan not found for this child")
    
    return vasu

@router.get("/lapsi/{lapsi_id}/historia", response_model=List[VasuSuunnitelma])
def get_all_vasu_by_lapsi(
    lapsi_id: int,
    current_user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Check if child exists and user has access
    lapsi = lapsi_service.get_lapsi(db, lapsi_id)
    if not lapsi:
        raise HTTPException(status_code=404, detail="Child not found")
    
    # Role-based access
    if current_user.rooli == HenkilostoRooli.OPETTAJA:
        if lapsi.ryhma not in current_user.ryhmat:
            raise HTTPException(status_code=403, detail="Access denied to this child")
    
    return vasu_service.get_all_vasu_by_lapsi(db, lapsi_id)

@router.post("/", response_model=VasuSuunnitelma, status_code=status.HTTP_201_CREATED)
def create_vasu(
    vasu: VasuSuunnitelmaCreate,
    current_user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Only teachers and directors can create VASU plans
    if current_user.rooli not in [HenkilostoRooli.JOHTAJA, HenkilostoRooli.OPETTAJA, HenkilostoRooli.SOSIONOMI]:
        raise HTTPException(status_code=403, detail="Insufficient permissions to create VASU plans")
    
    # Check if child exists and user has access
    lapsi = lapsi_service.get_lapsi(db, vasu.lapsi_id)
    if not lapsi:
        raise HTTPException(status_code=404, detail="Child not found")
    
    # Teachers can only create VASU plans for children in their groups
    if current_user.rooli == HenkilostoRooli.OPETTAJA:
        if lapsi.ryhma not in current_user.ryhmat:
            raise HTTPException(status_code=403, detail="Cannot create VASU plan for child in this group")
    
    result = vasu_service.create_vasu(db, vasu, current_user.id)
    if not result:
        raise HTTPException(status_code=400, detail="Failed to create VASU plan")
    
    return result

@router.put("/{vasu_id}", response_model=VasuSuunnitelma)
def update_vasu(
    vasu_id: int,
    vasu_update: VasuSuunnitelmaUpdate,
    current_user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Check if VASU exists
    existing_vasu = vasu_service.get_vasu(db, vasu_id)
    if not existing_vasu:
        raise HTTPException(status_code=404, detail="VASU plan not found")
    
    # Check access permissions
    if current_user.rooli == HenkilostoRooli.OPETTAJA:
        # Get the child to check group access
        lapsi = lapsi_service.get_lapsi(db, existing_vasu.lapsi_id)
        if not lapsi or lapsi.ryhma not in current_user.ryhmat:
            raise HTTPException(status_code=403, detail="Access denied to this VASU plan")
    
    updated_vasu = vasu_service.update_vasu(db, vasu_id, vasu_update, current_user.id)
    if not updated_vasu:
        raise HTTPException(status_code=404, detail="VASU plan not found")
    
    return updated_vasu

@router.delete("/{vasu_id}")
def delete_vasu(
    vasu_id: int,
    current_user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Only directors can delete VASU plans
    if current_user.rooli != HenkilostoRooli.JOHTAJA:
        raise HTTPException(status_code=403, detail="Only directors can delete VASU plans")
    
    success = vasu_service.delete_vasu(db, vasu_id, current_user.id)
    if not success:
        raise HTTPException(status_code=404, detail="VASU plan not found")
    
    return {"message": "VASU plan deleted"}