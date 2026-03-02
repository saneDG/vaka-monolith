from sqlalchemy.orm import Session
from sqlalchemy import and_, desc, func
from typing import List, Optional
from datetime import datetime, date
from ..models.kirjautuminen import Kirjautuminen, KirjautuminenTyyppi
from ..models.lapsi import Lapsi
from ..models.henkilo import Henkilo, HenkilostoRyhma
from ..schemas.kirjautuminen import KirjautuminenCreate, PaikallaOleva, RyhmanTilanne
from ..core.audit import log_audit_event

def create_kirjautuminen(db: Session, kirjautuminen: KirjautuminenCreate, current_user_id: int) -> Optional[Kirjautuminen]:
    # Check if child exists
    lapsi = db.query(Lapsi).filter(Lapsi.id == kirjautuminen.lapsi_id, Lapsi.poistettu == False).first()
    if not lapsi:
        return None
    
    # Check for duplicate check-ins
    if kirjautuminen.tyyppi == KirjautuminenTyyppi.TULO:
        latest_entry = db.query(Kirjautuminen).filter(
            Kirjautuminen.lapsi_id == kirjautuminen.lapsi_id
        ).order_by(desc(Kirjautuminen.timestamp)).first()
        
        if latest_entry and latest_entry.tyyppi == KirjautuminenTyyppi.TULO:
            # Already checked in, don't allow duplicate
            return None
    
    # Create attendance record
    db_kirjautuminen = Kirjautuminen(
        lapsi_id=kirjautuminen.lapsi_id,
        tyyppi=kirjautuminen.tyyppi,
        kirjaaja_id=current_user_id,
        huomiot=kirjautuminen.huomiot
    )
    db.add(db_kirjautuminen)
    db.commit()
    db.refresh(db_kirjautuminen)
    
    # Log audit event
    log_audit_event(
        db=db,
        user_id=current_user_id,
        action="CREATE",
        table="kirjautumiset",
        target_id=db_kirjautuminen.id,
        new_values={
            "lapsi_id": kirjautuminen.lapsi_id,
            "tyyppi": kirjautuminen.tyyppi.value,
            "lapsi_nimi": f"{lapsi.etunimi} {lapsi.sukunimi}"
        }
    )
    
    return db_kirjautuminen

def get_paikalla_olevat(db: Session, ryhma: Optional[str] = None) -> List[PaikallaOleva]:
    # Get the latest attendance record for each child
    subquery = db.query(
        Kirjautuminen.lapsi_id,
        func.max(Kirjautuminen.timestamp).label('latest_timestamp')
    ).group_by(Kirjautuminen.lapsi_id).subquery()
    
    # Join with the actual records to get the type
    query = db.query(
        Lapsi.id.label('lapsi_id'),
        Lapsi.etunimi,
        Lapsi.sukunimi,
        Lapsi.ryhma,
        Kirjautuminen.timestamp.label('tulo_aika')
    ).join(
        Kirjautuminen, Lapsi.id == Kirjautuminen.lapsi_id
    ).join(
        subquery, and_(
            Kirjautuminen.lapsi_id == subquery.c.lapsi_id,
            Kirjautuminen.timestamp == subquery.c.latest_timestamp
        )
    ).filter(
        Lapsi.poistettu == False,
        Kirjautuminen.tyyppi == KirjautuminenTyyppi.TULO
    )
    
    if ryhma:
        query = query.filter(Lapsi.ryhma == ryhma)
    
    return query.all()

def get_kirjautumiset_by_date(db: Session, target_date: date, ryhma: Optional[str] = None) -> List[Kirjautuminen]:
    query = db.query(Kirjautuminen).join(Lapsi).filter(
        func.date(Kirjautuminen.timestamp) == target_date,
        Lapsi.poistettu == False
    )
    
    if ryhma:
        query = query.filter(Lapsi.ryhma == ryhma)
    
    return query.order_by(desc(Kirjautuminen.timestamp)).all()

def get_lapsi_kirjautumiset(db: Session, lapsi_id: int, limit: int = 50) -> List[Kirjautuminen]:
    return db.query(Kirjautuminen).filter(
        Kirjautuminen.lapsi_id == lapsi_id
    ).order_by(desc(Kirjautuminen.timestamp)).limit(limit).all()

def calculate_age_in_years(birth_date: date) -> int:
    today = date.today()
    return today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))

def get_ryhman_tilanne(db: Session, ryhma: str) -> RyhmanTilanne:
    # Get currently present children in the group
    paikalla_olevat = get_paikalla_olevat(db, ryhma)
    
    # Count children by age
    alle_3v_maara = 0
    yli_3v_maara = 0
    
    for lapsi in paikalla_olevat:
        # Get birth date for age calculation
        lapsi_obj = db.query(Lapsi).filter(Lapsi.id == lapsi.lapsi_id).first()
        if lapsi_obj:
            age = calculate_age_in_years(lapsi_obj.syntymaika)
            if age < 3:
                alle_3v_maara += 1
            else:
                yli_3v_maara += 1
    
    # Get active staff count in the group
    henkilosto_maara = db.query(Henkilo).join(HenkilostoRyhma).filter(
        HenkilostoRyhma.ryhma == ryhma,
        Henkilo.aktiivinen == True
    ).count()
    
    # Calculate ratio and check if limits are exceeded
    lapsi_maara = len(paikalla_olevat)
    suhde = lapsi_maara / henkilosto_maara if henkilosto_maara > 0 else float('inf')
    
    # Check legal limits: 1:4 for under 3, 1:7 for over 3
    max_alle_3v = henkilosto_maara * 4
    max_yli_3v = henkilosto_maara * 7
    
    raja_ylittynyt = (alle_3v_maara > max_alle_3v) or (yli_3v_maara > max_yli_3v)
    
    return RyhmanTilanne(
        ryhma=ryhma,
        lapsi_maara=lapsi_maara,
        henkilosto_maara=henkilosto_maara,
        suhde=round(suhde, 2),
        raja_ylittynyt=raja_ylittynyt,
        alle_3v_maara=alle_3v_maara,
        yli_3v_maara=yli_3v_maara
    )

def get_all_ryhmat_tilanne(db: Session) -> List[RyhmanTilanne]:
    # Get all unique groups
    ryhmat = db.query(Lapsi.ryhma).filter(Lapsi.poistettu == False).distinct().all()
    
    tilanteet = []
    for (ryhma,) in ryhmat:
        tilanne = get_ryhman_tilanne(db, ryhma)
        tilanteet.append(tilanne)
    
    return tilanteet