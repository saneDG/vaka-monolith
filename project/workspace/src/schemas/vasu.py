from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class VasuSuunnitelmaBase(BaseModel):
    kehitystavoitteet: Optional[str] = None
    tuen_tarve: Optional[str] = None
    arviointi: Optional[str] = None

class VasuSuunnitelmaCreate(VasuSuunnitelmaBase):
    lapsi_id: int

class VasuSuunnitelmaUpdate(VasuSuunnitelmaBase):
    pass

class VasuSuunnitelma(VasuSuunnitelmaBase):
    id: int
    lapsi_id: int
    luotu: datetime
    paivitetty: datetime
    luoja_id: int
    versio: int
    
    class Config:
        from_attributes = True

class VasuSuunnitelmaWithDetails(VasuSuunnitelma):
    lapsi_nimi: str
    luoja_nimi: str
    
    class Config:
        from_attributes = True