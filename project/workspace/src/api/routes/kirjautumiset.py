from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date
from ...core.database import get_db
from ...core.security import verify_token
from ...schemas.kirjautuminen import Kirjautuminen, KirjautuminenCreate, PaikallaOleva, RyhmanTilanne
from ...schemas.henkilo import CurrentUser
from ...services import kirjautuminen_service, henkilo_service
from ...models.henkilo import HenkilostoRooli

router = APIRouter(prefix="/api/kirjautumiset", tags=["kirjautumiset"])

def get_current_user(token: str = Depends(verify_token), db: Session = Depends(get_db)) -> CurrentUser:
    user_id = token.get("sub")
    if not user_id:
        raise HTTPException(status_code=401, detail="Invalid token")
    
    user = henkilo_service.get_current_user_info(db, int(user_id))
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    
    return user

@router.post("/", response_model=Kirjautuminen, status_code=status.HTTP_201_CREATED)
def create_kirjautuminen(
    kirjautuminen: KirjautuminenCreate,
    current_user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    result = kirjautuminen_service.create_kirjautuminen(db, kirjautuminen, current_user.id)
    if not result:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Duplicate check-in or child not found"
        )
    
    return result

@router.get("/paikalla", response_model=List[PaikallaOleva])
def get_paikalla_olevat(
    ryhma: Optional[str] = None,
    current_user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Role-based access: teachers can only see their own groups
    if current_user.rooli == HenkilostoRooli.OPETTAJA:
        if ryhma and ryhma not in current_user.ryhmat:
            raise HTTPException(status_code=403, detail="Access denied to this group")
        
        # If no specific group requested, show all groups the teacher has access to
        if not ryhma:
            all_present = []
            for teacher_ryhma in current_user.ryhmat:
                present = kirjautuminen_service.get_paikalla_olevat(db, teacher_ryhma)
                all_present.extend(present)
            return all_present
    
    return kirjautuminen_service.get_paikalla_olevat(db, ryhma)

@router.get("/paiva/{target_date}", response_model=List[Kirjautuminen])
def get_kirjautumiset_by_date(
    target_date: date,
    ryhma: Optional[str] = None,
    current_user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Role-based access
    if current_user.rooli == HenkilostoRooli.OPETTAJA:
        if ryhma and ryhma not in current_user.ryhmat:
            raise HTTPException(status_code=403, detail="Access denied to this group")
        
        # For teachers without specific group, get from all their groups
        if not ryhma:
            all_records = []
            for teacher_ryhma in current_user.ryhmat:
                records = kirjautuminen_service.get_kirjautumiset_by_date(db, target_date, teacher_ryhma)
                all_records.extend(records)
            return sorted(all_records, key=lambda x: x.timestamp, reverse=True)
    
    return kirjautuminen_service.get_kirjautumiset_by_date(db, target_date, ryhma)

@router.get("/lapsi/{lapsi_id}", response_model=List[Kirjautuminen])
def get_lapsi_kirjautumiset(
    lapsi_id: int,
    limit: int = 50,
    current_user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Check if user has access to this child
    from ...services import lapsi_service
    lapsi = lapsi_service.get_lapsi(db, lapsi_id)
    if not lapsi:
        raise HTTPException(status_code=404, detail="Child not found")
    
    # Role-based access
    if current_user.rooli == HenkilostoRooli.OPETTAJA:
        if lapsi.ryhma not in current_user.ryhmat:
            raise HTTPException(status_code=403, detail="Access denied to this child")
    
    return kirjautuminen_service.get_lapsi_kirjautumiset(db, lapsi_id, limit)

@router.get("/ratio/{ryhma}", response_model=RyhmanTilanne)
def get_ryhman_tilanne(
    ryhma: str,
    current_user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Role-based access
    if current_user.rooli == HenkilostoRooli.OPETTAJA:
        if ryhma not in current_user.ryhmat:
            raise HTTPException(status_code=403, detail="Access denied to this group")
    
    return kirjautuminen_service.get_ryhman_tilanne(db, ryhma)

@router.get("/ratio", response_model=List[RyhmanTilanne])
def get_all_ryhmat_tilanne(
    current_user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Role-based access
    if current_user.rooli == HenkilostoRooli.OPETTAJA:
        # Teachers can only see their own groups
        tilanteet = []
        for ryhma in current_user.ryhmat:
            tilanne = kirjautuminen_service.get_ryhman_tilanne(db, ryhma)
            tilanteet.append(tilanne)
        return tilanteet
    
    # Directors can see all groups
    return kirjautuminen_service.get_all_ryhmat_tilanne(db)