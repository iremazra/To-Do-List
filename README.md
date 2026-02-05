# Multi-Service To-Do Application
**To-Do List**, sadece bir görev yönetimi aracı değil, modern backend mimarisi ve konteynerizasyon prensipleri uygulanarak geliştirilmiş bir mikroservis tabanlı uygulamadır. "writer-service ve auth-service" olmak üzere 
2 mikroservisten oluşur. **auth-service**, kullanıcının kayıt olması, giriş yapması ve token oluşturma görevleriyle ilgilenir. Kullanıcı giriş yaptıktan sonra sistem kullanıcıya bir token verir. Lullanıcı bu token'i manuel 
olarak writer-service'i authorize etmek için kullanır. Kullanıcı authorize olduktan sonra **writer-service** ile to-do-list'lerini veritabanına kaydedebilir. Ayrıca to-do-list'lerini silebilir, güncelleyebilir, silebilir 
ve görüntüleyebilir. Böylece her mikroservis kendi göreviyle ilgilenir. 

## Mimari Özellikler
* **Microservices Ready:** Uygulama, kimlik doğrulama (auth-service) gibi modüler servislere ayrılmıştır.
* **Dockerized Environment:** Her servis kendi Docker konteynerinde izole bir şekilde çalışır.
* **Persistence:** Veriler, sistem kapansa bile korunacak şekilde veritabanı entegrasyonuna sahiptir.

## Teknoloji Yığını
* **Backend:** Python / Fastapi
* **Containerization:** Dockerfile & Docker-Compose.yaml
* **Architecture:** Microservices / REST API.
* **Database:** Postgresql

## Kurulum ve Çalıştırma
```bash
git clone [https://github.com/iremazra/To-do-list.git](https://github.com/iremazra/To-do-list.git)
cd To-do-list
docker build -t auth-service ./auth-service
# (Varsa docker-compose komutlarını ekle)
