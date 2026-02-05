from sqlite3 import OperationalError
from models import Base
from database import engine
Base.metadata.create_all(bind=engine)
print("Tables created successfully")
try:
    Base.metadata.create_all(bind=engine)
    print("✔ Tablolar başarıyla oluşturuldu")
except OperationalError as e:
    print(f"❌ Veritabanı bağlantı hatası: {e}")