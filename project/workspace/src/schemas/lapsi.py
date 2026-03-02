from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import date, datetime

class VanhempiBase(BaseModel):
    nimi: str
    puhelin: str
    email: EmailStr
    jarjestys: int

class VanhempiCreate(VanhempiBase):
    pass

class Vanhempi(VanhempiBase):
    id: int
    lapsi_id: int
    luotu: datetime
    paivitetty: datetime
    
    class Config:
        from_attributes = True

class LapsiBase(BaseModel):
    etunimi: str
    sukunimi: str
    syntymaika: date
    ryhma: str
    erityistarpeet: Optional[str] = None
    allergiat: Optional[str] = None

class LapsiCreate(LapsiBase):
    vanhemmat: List[VanhempiCreate]

class LapsiUpdate(BaseModel):
    etunimi: Optional[str] = None
    sukunimi: Optional[str] = None
    syntymaika: Optional[date] = None
    ryhma: Optional[str] = None
    erityistarpeet: Optional[str] = None
    allergiat: Optional[str] = None

class Lapsi(LapsiBase):
    id: int
    luotu: datetime
    paivitetty: datetime
    poistettu: bool
    poistettu_aika: Optional[datetime] = None
    vanhemmat: List[Vanhempi] = []
    
    class Config:
        from_attributes = True

class LapsiList(BaseModel):
    id: int
    etunimi: str
    sukunimi: str
    ryhma: str
    syntymaika: date
    
    class Config:
        from_attributes = True