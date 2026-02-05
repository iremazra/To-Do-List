
from datetime import datetime, timedelta #timedelta-> Zamana süre ekleyebil ek için kullanılır.
from jose import JWTError, jwt
from typing import Optional

SECRET_KEY="secret_key_123456" #toekn'ı imzalamak ve doğrulamak için kullanılır. Bu token gerçekten benim sunucumdan mı geldi, dışarıdan bir saldırgan mı uydurdu.
ALGORITHM="HS256"  # HMAC SHA-256 algoritması
ACCESS_TOKEN_EXPIRE_MINUTES = 30  # Erişim token'ının geçerlilik süresi (dakika cinsinden)

def create_access_token(data:dict,expires_delta: Optional[timedelta]=None):
    
   to_encode=data.copy()  # Gelen data sözlüğünü (örneğin {"sub ":"mosoon"}) kopyalıyoruz. Çünkü orijinal data nesnesini değiştirmek istemiyoruz.

   if expires_delta: 
      expire=datetime.utcnow() + expires_delta  #Eğer dışarıdan süre verildiyse (expires_delta), onu ekliyoruz.
   else: #UTC KULLANMAK ÖNEMLİDİR ÇÜNKÜ SUNUCULAR FARKLI ZAMAN DİLİMİNDE OLABİLİR.
      expire=datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES) #şu andan sonra 30 dakika sonrası
  
   to_encode.update({"exp":expire})
   #Token'a expiration(geçerlilik süresi) eklenir. Bu claim JWT standartında "exp" olarak geçer.
   #Bu  süreye ulaşıldığında token geçersiz olur.

   encoded_jwt=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)

   return encoded_jwt  # Oluşturulan token'ı döndürür

   
