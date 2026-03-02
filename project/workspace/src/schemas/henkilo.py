from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import datetime
from ..models.henkilo import HenkilostoRooli

class HenkilostoRyhmaBase(BaseModel):
    ryhma: str

class HenkilostoRyhmaCreate(HenkilostoRyhmaBase):
    pass

class HenkilostoRyhma(HenkilostoRyhmaBase):
    id: int
    henkilosto_id: int
    luotu: datetime
    
    class Config:
        from_attributes = True

class HenkilostoBase(BaseModel):
    nimi: str
    rooli: HenkilostoRooli
    email: EmailStr

class HenkilostoCreate(HenkilostoBase):
    salasana: str
    ryhmat: List[str]

class HenkilostoUpdate(BaseModel):
    nimi: Optional[str] = None
    rooli: Optional[HenkilostoRooli] = None
    email: Optional[EmailStr] = None
    aktiivinen: Optional[bool] = None
    ryhmat: Optional[List[str]] = None

class Henkilo(HenkilostoBase):
    id: int
    aktiivinen: bool
    luotu: datetime
    paivitetty: datetime
    ryhmat: List[HenkilostoRyhma] = []
    
    class Config:
        from_attributes = True

class HenkilostoList(BaseModel):
    id: int
    nimi: str
    rooli: HenkilostoRooli
    email: str
    aktiivinen: bool
    ryhmat: List[str] = []
    
    class Config:
        from_attributes = True

class LoginRequest(BaseModel):
    email: EmailStr
    salasana: str

class Token(BaseModel):
    access_token: str
    token_type: str

class CurrentUser(BaseModel):
    id: int
    nimi: str
    rooli: HenkilostoRooli
    email: str
    ryhmat: List[str] = []
    
    class Config:
        from_attributes = True