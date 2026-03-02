from functools import wraps
from typing import Any, Dict, Optional
from sqlalchemy.orm import Session
from datetime import datetime
import json
from ..models.audit_log import AuditLog

def audit_log(action: str, table: str):
    """Decorator to log all write operations for audit trail"""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Extract database session and user info from arguments
            db: Optional[Session] = None
            user_id: Optional[int] = None
            
            # Find db session in arguments
            for arg in args:
                if isinstance(arg, Session):
                    db = arg
                    break
            
            # Find user_id in kwargs
            if 'current_user' in kwargs:
                user_id = kwargs['current_user'].id
            elif 'user_id' in kwargs:
                user_id = kwargs['user_id']
            
            # Execute the function
            result = func(*args, **kwargs)
            
            # Log the action if we have a database session
            if db and user_id:
                try:
                    # Extract target ID from result if it's an object with id
                    target_id = None
                    if hasattr(result, 'id'):
                        target_id = result.id
                    elif isinstance(result, dict) and 'id' in result:
                        target_id = result['id']
                    
                    # Create audit log entry
                    audit_entry = AuditLog(
                        kayttaja_id=user_id,
                        toiminto=action,
                        taulu=table,
                        kohde_id=target_id,
                        timestamp=datetime.utcnow()
                    )
                    
                    db.add(audit_entry)
                    db.commit()
                except Exception as e:
                    # Don't fail the main operation if audit logging fails
                    print(f"Audit logging failed: {e}")
            
            return result
        return wrapper
    return decorator

def log_audit_event(
    db: Session,
    user_id: int,
    action: str,
    table: str,
    target_id: Optional[int] = None,
    old_values: Optional[Dict[str, Any]] = None,
    new_values: Optional[Dict[str, Any]] = None,
    ip_address: Optional[str] = None,
    user_agent: Optional[str] = None
):
    """Manually log an audit event"""
    audit_entry = AuditLog(
        kayttaja_id=user_id,
        toiminto=action,
        taulu=table,
        kohde_id=target_id,
        vanhat_arvot=old_values,
        uudet_arvot=new_values,
        timestamp=datetime.utcnow(),
        ip_osoite=ip_address,
        user_agent=user_agent
    )
    
    db.add(audit_entry)
    db.commit()