from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from datetime import timedelta
from ...core.database import get_db
from ...core.security import create_access_token, verify_token
from ...schemas.henkilo import LoginRequest, Token, CurrentUser
from ...services import henkilo_service
from ...core.audit import log_audit_event

router = APIRouter(prefix="/api/auth", tags=["auth"])
security = HTTPBearer()

@router.post("/login", response_model=Token)
def login(
    login_data: LoginRequest,
    db: Session = Depends(get_db)
):
    user = henkilo_service.authenticate_user(db, login_data.email, login_data.salasana)
    if not user:
        # Log failed login attempt
        log_audit_event(
            db=db,
            user_id=0,  # Unknown user
            action="LOGIN_FAILED",
            table="henkilosto",
            new_values={"email": login_data.email}
        )
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Create access token
    access_token = create_access_token(data={"sub": str(user.id)})
    
    # Log successful login
    log_audit_event(
        db=db,
        user_id=user.id,
        action="LOGIN_SUCCESS",
        table="henkilosto",
        target_id=user.id
    )
    
    return {"access_token": access_token, "token_type": "bearer"}

@router.get("/me", response_model=CurrentUser)
def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    token = credentials.credentials
    payload = verify_token(token)
    user_id = payload.get("sub")
    
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    user = henkilo_service.get_current_user_info(db, int(user_id))
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    return user

@router.post("/logout")
def logout(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    token = credentials.credentials
    payload = verify_token(token)
    user_id = payload.get("sub")
    
    if user_id:
        # Log logout
        log_audit_event(
            db=db,
            user_id=int(user_id),
            action="LOGOUT",
            table="henkilosto",
            target_id=int(user_id)
        )
    
    return {"message": "Successfully logged out"}