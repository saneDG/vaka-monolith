from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..core.database import Base
import enum

class HenkilostoRooli(str, enum.Enum):
    JOHTAJA = "JOHTAJA"
    OPETTAJA = "OPETTAJA"
    LASTENHOITAJA = "LASTENHOITAJA"
    SOSIONOMI = "SOSIONOMI"

class Henkilo(Base):
    __tablename__ = "henkilosto"
    
    id = Column(Integer, primary_key=True, index=True)
    nimi = Column(String(200), nullable=False)
    rooli = Column(Enum(HenkilostoRooli), nullable=False)
    salasana_hash = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    aktiivinen = Column(Boolean, default=True)
    luotu = Column(DateTime(timezone=True), server_default=func.now())
    paivitetty = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relationships
    ryhmat = relationship("HenkilostoRyhma", back_populates="henkilo", cascade="all, delete-orphan")
    kirjautumiset = relationship("Kirjautuminen", back_populates="kirjaaja")
    vasu_suunnitelmat = relationship("VasuSuunnitelma", back_populates="luoja")
    audit_logs = relationship("AuditLog", back_populates="kayttaja")

class HenkilostoRyhma(Base):
    __tablename__ = "henkilosto_ryhmat"
    
    id = Column(Integer, primary_key=True, index=True)
    henkilosto_id = Column(Integer, ForeignKey("henkilosto.id", ondelete="CASCADE"), nullable=False)
    ryhma = Column(String(50), nullable=False)
    luotu = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    henkilo = relationship("Henkilo", back_populates="ryhmat")