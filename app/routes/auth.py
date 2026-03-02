from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm
from app.schemas.user import UserCreate, UserResponse
from app.models.user import User
from app.database import get_db
from app.utils.security import hash_password
from app.utils.security import verify_password, create_access_token

router = APIRouter(tags=["Auth"])

#login route
@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):

    # find user by email(from_data.username)
    user = db.query(User).filter(User.email == form_data.username).first()
    if not user:
        raise HTTPException(status_code= 401, detail= "Invalid credentials")
    
    # verify password
    if not verify_password(form_data.password, user.password):
        raise HTTPException(status_code= 401, detail= "Invalid credentials")
    
    # create JWT token 
    access_token = create_access_token({"sub" : user.email})
    return {"access_token": access_token, "token_type": "bearer"}


@router.post("/register", response_model= UserResponse)
def register (user: UserCreate, db: Session = Depends(get_db)):

    existing_user = db.query(User).filter(User.email == user.email).first()

    if existing_user:
        raise HTTPException(status_code= 400, detail= "Email already registered")
    
# hash password    
    hashed_pwd = hash_password(user.password)

# creating new object
    new_user = User (
        username= user.username,
        email= user.email,
        password= hashed_pwd
    )

# save to the database
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user




