#database.py
#veri tabanı bağlantısını yöneteceğiz

from sqlalchemy import create_engine #veritabanına bağlanmak için motor oluşturur.
from sqlalchemy.ext.declarative import declarative_base #SQLAlchemy modelleri için temel sınıf 
#Bu sayese "model" olarak tanımladığımız sınıflar (örneğin user) veritabanı tablolrıyla eşleştirilebilir.
from sqlalchemy.orm import sessionmaker #veri tabanı bağlantı oturumu yaratır. Çünkü veritabanına crud sorguları yapacağız
import os

DB_HOST=os.getenv("DB_HOST","db") # Docker içinde genellikle veri tabanı servisine "db" adı verilir
DB_NAME=os.getenv("DB_NAME","numbersdb") #DB_NAME bağlanacağımız veritabanının adı. Yine ortamdan alınır. yoksa "numbersdb" varsayılan olarak kullanılır
DB_USER=os.getenv("DB_USER","postgres") #
DB_PASSWORD=os.getenv("DB_PASSWORD","postgres")
#Geliştirme ortamlarında genelde şifre ve kullanıcı "postgres" olarak bırakılır. Ama gerçek projelerde  .env kullanılır ve bu bilgiler gizli tutulur.

DATABASE_URL=f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:5432/{DB_NAME}" #veri tabanına bağlanmak için gerekli urk oluşturulur

engine=create_engine(DATABASE_URL) #bu motor, veri tabanına bağlantıyı ve işlemleri yönetecek olan yapıdır. #bu nesneye ihtiyaç duyan tüm işlemler için temel bağlantı noktasıdrı
SessionLocal=sessionmaker(autocommit=False, autoflush=False,bind=engine)
#oturum oluşturucu sınıf
#auttocommit=False -> Otomatik olarak commit etmesin. Böylece işlemi manuel kontrol ederiz. (örneğin db.commit())
#autoflush=False ->oturum nesnesi her sorguda belleği otomatik temizlemesin 
#bind=engine ->Oluşturulan ortamların, yukarıda oluşturduğumuz "engine" ile veritabanına bağlanmasını sağlar.
#BUNU GENELDE "db=SessionLocal()" ŞEKLİNDE ÇAĞIRARAK KULLANIRIZ

Base=declarative_base()
#SQLAlchemy model sınıflarımız (User,Number, vs.) bu base sınıfını kalıtım alır
#BU SAYEDE MODEL SINIFLARI VERİTABANI TABLOLARINA DÖNÜŞEBİLİR
#Base.meadata.create_all(bind=engine)-> gibi komutlarla  tablolar otomatik olarak veri tabanında oluşturulabilir.

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        