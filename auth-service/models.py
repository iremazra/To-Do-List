from sqlalchemy import Column, Integer, String #Sütun tanımlama için gerekli sınıfları içe aktarıyoruz
from database import Base # database.py dosyasında oluşturduğumuz Base nesnesini içe aktarıyoruz. Bu sınıf, SQLAlchemy modellerimiz için temel sınıf olacak
#Base, SQLAlchemy'nin tabloları tanıyıp veri tabanında oluşturması için gerekli sınıftır

class User(Base):# User sınıfı,Base'ten kalıtım alarak bir kullanıcı tablosu oluşturur. SQLAlchemy'e "bu sınıf veritabanı tablosdur" diyoruz.
    __tablename__ = "users" #Bu sınıfın veritabanındaki tablosunun adı "users" olacak
    id = Column(Integer, primary_key=True, index=True) #id sütunu, Integer tipinde ve birincil anahtar olarak tanımlanır. Ayrıca indeksi de vardır.
    username = Column(String, unique=True, index=True) # kullanıcı adı
    email = Column(String, unique=True, index=True) #email sütunu, String tipinde, benzersiz ve indeksi olan bir sütundur.
    hashed_password = Column(String) #hashed_password sütunu, String tipinde ve şifrelenmiş parolayı tutar.
    #Şifre güvenli şekilde saklanır (düz yazılmaz)