from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..core.database import Base
import enum

class KirjautuminenTyyppi(str, enum.Enum):
    TULO = "TULO"
    LAHTO = "LAHTO"

class Kirjautuminen(Base):
    __tablename__ = "kirjautumiset"
    
    id = Column(Integer, primary_key=True, index=True)
    lapsi_id = Column(Integer, ForeignKey("lapset.id", ondelete="CASCADE"), nullable=False)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    tyyppi = Column(Enum(KirjautuminenTyyppi), nullable=False)
    kirjaaja_id = Column(Integer, ForeignKey("henkilosto.id"), nullable=False)
    huomiot = Column(Text)
    
    # Relationships
    lapsi = relationship("Lapsi", back_populates="kirjautumiset")
    kirjaaja = relationship("Henkilo", back_populates="kirjautumiset")