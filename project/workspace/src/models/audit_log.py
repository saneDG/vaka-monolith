from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..core.database import Base

class AuditLog(Base):
    __tablename__ = "audit_log"
    
    id = Column(Integer, primary_key=True, index=True)
    kayttaja_id = Column(Integer, ForeignKey("henkilosto.id"), nullable=False)
    toiminto = Column(String(50), nullable=False)  # CREATE, UPDATE, DELETE, LOGIN, etc.
    taulu = Column(String(50), nullable=False)
    kohde_id = Column(Integer)
    vanhat_arvot = Column(JSON)
    uudet_arvot = Column(JSON)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    ip_osoite = Column(String(45))  # IPv6 max length
    user_agent = Column(Text)
    
    # Relationships
    kayttaja = relationship("Henkilo", back_populates="audit_logs")