from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..core.database import Base

class VasuSuunnitelma(Base):
    __tablename__ = "vasu_suunnitelmat"
    
    id = Column(Integer, primary_key=True, index=True)
    lapsi_id = Column(Integer, ForeignKey("lapset.id", ondelete="CASCADE"), nullable=False)
    kehitystavoitteet = Column(Text)
    tuen_tarve = Column(Text)
    arviointi = Column(Text)
    luotu = Column(DateTime(timezone=True), server_default=func.now())
    paivitetty = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    luoja_id = Column(Integer, ForeignKey("henkilosto.id"), nullable=False)
    versio = Column(Integer, default=1)
    
    # Relationships
    lapsi = relationship("Lapsi", back_populates="vasu_suunnitelmat")
    luoja = relationship("Henkilo", back_populates="vasu_suunnitelmat")