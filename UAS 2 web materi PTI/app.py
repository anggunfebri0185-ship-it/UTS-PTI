from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def materi():
    return render_template("materi.html")

# HARDWARE
@app.route("/hardware")
def hardware():
    return render_template("hardware.html")

@app.route("/cpu")
def cpu():
    return render_template("cpu.html")

@app.route("/ram")
def ram():
    return render_template("ram.html")

@app.route("/storage")
def storage():
    return render_template("storage.html")

@app.route("/input")
def input():
    return render_template("input.html")

@app.route("/output")
def output():
    return render_template("output.html")

# SOFTWARE
@app.route("/software")
def software():
    return render_template("software.html")

@app.route("/os")
def os():
    return render_template("os.html")

@app.route("/aplikasi")
def aplikasi():
    return render_template("aplikasi.html")

# DATABASE
@app.route("/database")
def database():
    return render_template("database.html")

@app.route("/db_pengertian")
def db_pengertian():
    return render_template("db_pengertian.html")

@app.route("/db_komponen")
def db_komponen():
    return render_template("db_komponen.html")

# JARINGAN
@app.route("/jaringan")
def jaringan():
    return render_template("jaringan.html")

@app.route("/jenis_jaringan")
def jenis_jaringan():
    return render_template("jenis_jaringan.html")

@app.route("/perangkat_jaringan")
def perangkat_jaringan():
    return render_template("perangkat_jaringan.html")

if __name__ == "__main__":
    app.run(debug=True)