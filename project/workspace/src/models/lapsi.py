from sqlalchemy import Column, Integer, String, Date, Text, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..core.database import Base

class Lapsi(Base):
    __tablename__ = "lapset"
    
    id = Column(Integer, primary_key=True, index=True)
    etunimi = Column(String(100), nullable=False)
    sukunimi = Column(String(100), nullable=False)
    syntymaika = Column(Date, nullable=False)
    ryhma = Column(String(50), nullable=False)
    erityistarpeet = Column(Text)
    allergiat = Column(Text)
    luotu = Column(DateTime(timezone=True), server_default=func.now())
    paivitetty = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    poistettu = Column(Boolean, default=False)
    poistettu_aika = Column(DateTime(timezone=True))
    
    # Relationships
    vanhemmat = relationship("Vanhempi", back_populates="lapsi", cascade="all, delete-orphan")
    kirjautumiset = relationship("Kirjautuminen", back_populates="lapsi")
    vasu_suunnitelmat = relationship("VasuSuunnitelma", back_populates="lapsi")

class Vanhempi(Base):
    __tablename__ = "vanhemmat"
    
    id = Column(Integer, primary_key=True, index=True)
    lapsi_id = Column(Integer, ForeignKey("lapset.id", ondelete="CASCADE"), nullable=False)
    nimi = Column(String(200), nullable=False)
    puhelin = Column(String(20), nullable=False)
    email = Column(String(255), nullable=False)
    jarjestys = Column(Integer, nullable=False)  # 1 for vanhempi1, 2 for vanhempi2
    luotu = Column(DateTime(timezone=True), server_default=func.now())
    paivitetty = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relationships
    lapsi = relationship("Lapsi", back_populates="vanhemmat")