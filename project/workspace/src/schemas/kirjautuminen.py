from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from ..models.kirjautuminen import KirjautuminenTyyppi

class KirjautuminenBase(BaseModel):
    lapsi_id: int
    tyyppi: KirjautuminenTyyppi
    huomiot: Optional[str] = None

class KirjautuminenCreate(KirjautuminenBase):
    pass

class Kirjautuminen(KirjautuminenBase):
    id: int
    timestamp: datetime
    kirjaaja_id: int
    
    class Config:
        from_attributes = True

class KirjautuminenWithDetails(Kirjautuminen):
    lapsi_nimi: str
    kirjaaja_nimi: str
    
    class Config:
        from_attributes = True

class PaikallaOleva(BaseModel):
    lapsi_id: int
    etunimi: str
    sukunimi: str
    ryhma: str
    tulo_aika: datetime
    
    class Config:
        from_attributes = True

class RyhmanTilanne(BaseModel):
    ryhma: str
    lapsi_maara: int
    henkilosto_maara: int
    suhde: float
    raja_ylittynyt: bool
    alle_3v_maara: int
    yli_3v_maara: int