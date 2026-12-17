# Flask Blog

Giriş yapıp yazı yayımlayabildiğiniz basit kişisel blog.

![Blog ana sayfası](docs/ekran.png)

## Özellikler

- Yazı listesi, yazı sayfası ve yeni yazı formu
- Oturumla korunan yazı ekleme
- Veritabanı gerektirmeyen JSON kaydı

## Teknolojiler

Python, Flask, Jinja2

## Çalıştırma

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
copy .env.example .env
```

`.env` dosyasındaki `SECRET_KEY`, `BLOG_USERNAME` ve `BLOG_PASSWORD` alanlarını doldurun. Rastgele bir `SECRET_KEY` üretmek için:

```powershell
.\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_hex(32))"
```

Sonra başlatın:

```powershell
.\start-blog.ps1
```

Blog http://127.0.0.1:5050 adresinde açılır. Bu alanlar boşsa uygulama bilerek başlamaz.
