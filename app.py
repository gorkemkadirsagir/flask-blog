import hmac
from flask import Flask, render_template, request, redirect, url_for, session, flash
from dotenv import load_dotenv
import os
import json
from datetime import date
from pathlib import Path

load_dotenv()
app = Flask(__name__)

def zorunlu(ad):
    """Gizli ayarların varsayılanı yoktur: eksikse uygulama açılmaz."""
    deger = os.getenv(ad)
    if not deger:
        raise RuntimeError(f"{ad} tanımlı değil. .env.example dosyasını .env olarak kopyalayıp doldur.")
    return deger

app.secret_key = zorunlu("SECRET_KEY")
KULLANICI = zorunlu("BLOG_USERNAME")
SIFRE = zorunlu("BLOG_PASSWORD")
app.config.update(SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE="Lax")

def esit(a, b):
    return hmac.compare_digest((a or "").encode(), b.encode())

YAZI_DOSYASI = Path(__file__).parent / "yazilar.json"

# İlk açılışta örnek yazılar kullanılır. Yeni yazılar yazilar.json dosyasına kaydedilir.
ornek_yazilar = [
    {"id": 1, "baslik": "Bloguma Hoş Geldin", "tarih": "21 Ekim 2026", "icerik": "Merhaba! Bu benim ilk blog yazım. İlgi alanlarımı ve öğrendiklerimi burada paylaşacağım."},
    {"id": 2, "baslik": "Programlamaya Başlıyorum", "tarih": "21 Ekim 2026", "icerik": "Bu dönem web programlama öğreniyorum. Küçük adımlarla HTML, CSS ve Python çalışıyorum."},
    {"id": 3, "baslik": "Hedeflerim", "tarih": "21 Ekim 2026", "icerik": "Daha fazla proje yaparak kendimi geliştirmek ve öğrendiklerimi burada paylaşmak istiyorum."},
]
if YAZI_DOSYASI.exists():
    yazilar = json.loads(YAZI_DOSYASI.read_text(encoding="utf-8"))
else:
    yazilar = ornek_yazilar.copy()

def yazilari_kaydet():
    YAZI_DOSYASI.write_text(
        json.dumps(yazilar, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

@app.route("/")
def ana_sayfa():
    return render_template("index.html", yazilar=yazilar)

@app.route("/yazi/<int:yazi_id>")
def yazi(yazi_id):
    if not session.get("giris_yapti"):
        return redirect(url_for("giris"))
    secilen = next((y for y in yazilar if y["id"] == yazi_id), None)
    if secilen is None:
        return "Yazı bulunamadı", 404
    return render_template("yazi.html", yazi=secilen)

@app.route("/yazi/yeni", methods=["GET", "POST"])
def yeni_yazi():
    if not session.get("giris_yapti"):
        return redirect(url_for("giris"))
    if request.method == "POST":
        baslik = request.form.get("baslik", "").strip()
        icerik = request.form.get("icerik", "").strip()
        if not baslik or not icerik:
            flash("Başlık ve içerik alanlarını doldur.")
            return render_template("yeni_yazi.html")
        aylar = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
        bugun = date.today()
        yeni = {
            "id": max((yazi["id"] for yazi in yazilar), default=0) + 1,
            "baslik": baslik,
            "tarih": f"{bugun.day} {aylar[bugun.month - 1]} {bugun.year}",
            "icerik": icerik,
        }
        yazilar.insert(0, yeni)
        yazilari_kaydet()
        return redirect(url_for("yazi", yazi_id=yeni["id"]))
    return render_template("yeni_yazi.html")

@app.route("/giris", methods=["GET", "POST"])
def giris():
    if request.method == "POST":
        if esit(request.form.get("kullanici"), KULLANICI) and esit(request.form.get("sifre"), SIFRE):
            session["giris_yapti"] = True
            return redirect(url_for("ana_sayfa"))
        flash("Kullanıcı adı veya şifre yanlış.")
    return render_template("giris.html")

@app.route("/cikis")
def cikis():
    session.pop("giris_yapti", None)
    return redirect(url_for("ana_sayfa"))

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5050, debug=os.getenv("FLASK_DEBUG") == "1")
