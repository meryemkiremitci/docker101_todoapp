from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Görevleri bellekte tutuyoruz (sunucu kapanınca silinir, basit tutmak için).
gorevler = []


@app.route("/")
def anasayfa():
    # templates/index.html dosyasını açar ve gorevler listesini ona gönderir.
    return render_template("index.html", gorevler=gorevler)


@app.route("/ekle", methods=["POST"])
def ekle():
    # Formdaki "baslik" alanını okur.
    baslik = request.form.get("baslik", "").strip()
    if baslik:
        gorevler.append({"baslik": baslik, "yapildi": False})
    # İşlem bitince ana sayfaya geri yönlendirir.
    return redirect(url_for("anasayfa"))


@app.route("/tamamla/<int:index>")
def tamamla(index):
    if 0 <= index < len(gorevler):
        gorevler[index]["yapildi"] = not gorevler[index]["yapildi"]
    return redirect(url_for("anasayfa"))


@app.route("/sil/<int:index>")
def sil(index):
    if 0 <= index < len(gorevler):
        gorevler.pop(index)
    return redirect(url_for("anasayfa"))


if __name__ == "__main__":
    app.run(debug=True)
