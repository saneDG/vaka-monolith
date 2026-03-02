from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from ...core.database import get_db
from ...core.security import verify_token
from ...schemas.lapsi import Lapsi, LapsiCreate, LapsiUpdate, LapsiList
from ...schemas.henkilo import CurrentUser
from ...services import lapsi_service, henkilo_service
from ...models.henkilo import HenkilostoRooli

router = APIRouter(prefix="/api/lapset", tags=["lapset"])

def get_current_user(token: str = Depends(verify_token), db: Session = Depends(get_db)) -> CurrentUser:
    user_id = token.get("sub")
    if not user_id:
        raise HTTPException(status_code=401, detail="Invalid token")
    
    user = henkilo_service.get_current_user_info(db, int(user_id))
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    
    return user

@router.get("/", response_model=List[LapsiList])
def get_lapset(
    skip: int = 0,
    limit: int = 100,
    ryhma: Optional[str] = None,
    current_user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Role-based access: teachers can only see their own groups
    if current_user.rooli == HenkilostoRooli.OPETTAJA:
        if ryhma and ryhma not in current_user.ryhmat:
            raise HTTPException(status_code=403, detail="Access denied to this group")
        # If no specific group requested, show all groups the teacher has access to
        if not ryhma and current_user.ryhmat:
            # For teachers, we need to get children from all their groups
            all_lapset = []
            for teacher_ryhma in current_user.ryhmat:
                lapset = lapsi_service.get_lapset(db, skip=0, limit=1000, ryhma=teacher_ryhma)
                all_lapset.extend(lapset)
            return all_lapset[skip:skip+limit]
    
    lapset = lapsi_service.get_lapset(db, skip=skip, limit=limit, ryhma=ryhma)
    return lapset

@router.get("/{lapsi_id}", response_model=Lapsi)
def get_lapsi(
    lapsi_id: int,
    current_user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    lapsi = lapsi_service.get_lapsi(db, lapsi_id)
    if not lapsi:
        raise HTTPException(status_code=404, detail="Child not found")
    
    # Role-based access: teachers can only see children in their groups
    if current_user.rooli == HenkilostoRooli.OPETTAJA:
        if lapsi.ryhma not in current_user.ryhmat:
            raise HTTPException(status_code=403, detail="Access denied to this child")
    
    return lapsi

@router.post("/", response_model=Lapsi, status_code=status.HTTP_201_CREATED)
def create_lapsi(
    lapsi: LapsiCreate,
    current_user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Only directors and teachers can create children
    if current_user.rooli not in [HenkilostoRooli.JOHTAJA, HenkilostoRooli.OPETTAJA]:
        raise HTTPException(status_code=403, detail="Insufficient permissions")
    
    # Teachers can only create children in their groups
    if current_user.rooli == HenkilostoRooli.OPETTAJA:
        if lapsi.ryhma not in current_user.ryhmat:
            raise HTTPException(status_code=403, detail="Cannot create child in this group")
    
    return lapsi_service.create_lapsi(db, lapsi, current_user.id)

@router.put("/{lapsi_id}", response_model=Lapsi)
def update_lapsi(
    lapsi_id: int,
    lapsi_update: LapsiUpdate,
    current_user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Check if child exists and user has access
    existing_lapsi = lapsi_service.get_lapsi(db, lapsi_id)
    if not existing_lapsi:
        raise HTTPException(status_code=404, detail="Child not found")
    
    # Role-based access
    if current_user.rooli == HenkilostoRooli.OPETTAJA:
        if existing_lapsi.ryhma not in current_user.ryhmat:
            raise HTTPException(status_code=403, detail="Access denied to this child")
        
        # Teachers cannot move children to groups they don't have access to
        if lapsi_update.ryhma and lapsi_update.ryhma not in current_user.ryhmat:
            raise HTTPException(status_code=403, detail="Cannot move child to this group")
    
    updated_lapsi = lapsi_service.update_lapsi(db, lapsi_id, lapsi_update, current_user.id)
    if not updated_lapsi:
        raise HTTPException(status_code=404, detail="Child not found")
    
    return updated_lapsi

@router.delete("/{lapsi_id}")
def soft_delete_lapsi(
    lapsi_id: int,
    current_user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Only directors can soft delete
    if current_user.rooli != HenkilostoRooli.JOHTAJA:
        raise HTTPException(status_code=403, detail="Only directors can delete children")
    
    success = lapsi_service.soft_delete_lapsi(db, lapsi_id, current_user.id)
    if not success:
        raise HTTPException(status_code=404, detail="Child not found")
    
    return {"message": "Child marked as deleted"}

@router.delete("/{lapsi_id}/gdpr")
def gdpr_delete_lapsi(
    lapsi_id: int,
    current_user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Only directors can perform GDPR deletion
    if current_user.rooli != HenkilostoRooli.JOHTAJA:
        raise HTTPException(status_code=403, detail="Only directors can perform GDPR deletion")
    
    success = lapsi_service.gdpr_delete_lapsi(db, lapsi_id, current_user.id)
    if not success:
        raise HTTPException(status_code=404, detail="Child not found")
    
    return {"message": "Child data permanently deleted for GDPR compliance"}

@router.get("/search/", response_model=List[Lapsi])
def search_lapset(
    q: str,
    ryhma: Optional[str] = None,
    current_user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Role-based access for search
    if current_user.rooli == HenkilostoRooli.OPETTAJA:
        if ryhma and ryhma not in current_user.ryhmat:
            raise HTTPException(status_code=403, detail="Access denied to this group")
        
        # For teachers, search only in their groups
        if not ryhma:
            # Search across all teacher's groups
            all_results = []
            for teacher_ryhma in current_user.ryhmat:
                results = lapsi_service.search_lapset(db, q, teacher_ryhma)
                all_results.extend(results)
            return all_results
    
    return lapsi_service.search_lapset(db, q, ryhma)