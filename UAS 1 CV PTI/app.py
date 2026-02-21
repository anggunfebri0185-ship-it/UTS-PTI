from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def beranda():
    return render_template("Beranda.html")

@app.route("/tentang")
def tentang():
    return render_template("Tentang.html")

@app.route("/pendidikan")
def pendidikan():
    return render_template("Pendidikan.html")

@app.route("/pengalaman")
def pengalaman():
    return render_template("Pengalaman.html")

@app.route("/dokumen")
def dokumen():
    return render_template("Dokumen.html")

@app.route("/kontak")
def kontak():
    return render_template("Kontak.html")

if __name__ == "__main__":
    app.run(debug=True)