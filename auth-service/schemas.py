#Bu dosya, FastAPI ile gelen/giden verileri tanımlamak için kullanılır.
#Buradaki sınıflar Pydantic tabanlıdır.

from pydantic import BaseModel, EmailStr #Tüm şema sınıfları bu sınıftan kaılıtım alır. Pydantic'in temel veri modeli sınıfıdır.
#EmailStr-> Email doğrulaması yapar. FastAPI otomatik olarak gelen verinin email formatında olup olmadığını kontrol eder.

class UserCreate(BaseModel): #Bir kullanıcı oluşturmak için kullanılacak API'nın beklediği verileri temsil eder.
    username: str
    email: EmailStr
    password: str

class UserOut(BaseModel): #API'den dış dünyaya döneceğimiz kullanıcı verisini temsil eder.
    id: int
    username:str
    email: EmailStr

    #UserOut sınıfı, API'den kullanıcıya dönen veri modeli.
    #Şifre uygulamanın en hassas noktası bu yüzden asla istemciye dönmez.
    #UserOut gibii response semalarında yer almaz.

    class Config:
        from_attributes = True  # Pydantic v2 uyumlu
        #Config.orm_mode=True->Bu ayar, SQLAlchemy modellerinden (yani user modelinden) gelen verilerin  otomatik olarak bu şemaya dönüşşüm yapılmasına olanak sağlar.
        #Yani doğrudan model örneğini döndürebiliriz. (return db_user ) FastAPI bunu JSON'A çevirir.

class UserLogin(BaseModel): #Kullanıcı giriş işlemi için beklenen verileri temsil eder.
    username: str #Kullanıcı adıyla giriş yapılacağını varsayıyoruz
    password: str #Kullanıcının girdiği şifre
 
    