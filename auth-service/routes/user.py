#user.py
from fastapi import APIRouter, Depends, HTTPException, status
#APIRouter-> FastAPI'de farklı modülleri yönetmek için kullanılır.
#Depends-> FastAPI'de bağımlılıkları (örneğin veritabanı) otomatik olarak enjekte eder.
#HTTPException-> Hatalı durumlarda HTTP hatası fırlatmak için kullanılır.
#status-> HTTP durum kodlarını temsil eder.
from sqlalchemy.orm import Session
import schemas, models, crud, database, auth
from datetime import timedelta

# Yeni bir API yönlendirici oluşturuyoruz. router nesneesi oluşturuyoruz
#main.py dosyasında bu router dahil edilerek /register gibi endpointler aktif edilir.
router=APIRouter() #Bir APIRouter nesnesi oluşturduk.


@router.post("/register",response_model=schemas.UserOut)
def register_user(user:schemas.UserCreate, db:Session=Depends(database.get_db)):
    existing_user=db.query(models.User).filter(
        (models.User.username==user.username) | (models.User.email==user.email) 
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username or email already registered"
        )
    return crud.create_user(db=db, user=user)

@router.post("/login")
def login_user(
    login_req: schemas.UserLogin,   
    db: Session = Depends(database.get_db)
):
    user = crud.get_user_by_username(db=db, username=login_req.username)
    if not user:
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    from passlib.context import CryptContext
    pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
    hashed_password = str(user.hashed_password)
    if user.hashed_password is not None:
        hashed_password = str(user.hashed_password)
    else:
        hashed_password = ""
    if not pwd_context.verify(login_req.password, hashed_password):
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    access_token = auth.create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}
