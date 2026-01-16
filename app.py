from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# Koneksi DB
def get_db():
    return sqlite3.connect('database.db')

# Buat tabel
with get_db() as db:
    db.execute("""
    CREATE TABLE IF NOT EXISTS siswa (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nama TEXT,
        nis TEXT
        )
    """)
                    
with get_db() as db:
    db.execute("""
    CREATE TABLE IF NOT EXISTS buku (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        judul TEXT,
        jumlah INTEGER
        )
    """)

# READ
@app.route('/')
def index():
    db = get_db()
    data = db.execute("SELECT * FROM siswa").fetchall()
    return render_template('index.html', data=data)

@app.route('/buku')
def buku():
    db = get_db()
    data = db.execute("SELECT * FROM buku").fetchall()
    return render_template('buku/index.html', data=data)

# CREATE
@app.route('/tambah', methods=['GET', 'POST'])
def tambah():
    if request.method == 'POST':
        nama = request.form['nama']
        nis = request.form['nis']
        db = get_db()
        db.execute("INSERT INTO siswa (nama, nis) VALUES (?,?)",
                   (nama, nis))
        db.commit()
        return redirect(url_for('index'))
    return render_template('tambah.html')

@app.route('/tambah_buku', methods=['GET', 'POST'])
def tambah_buku():
    if request.method == 'POST':
        judul = request.form['judul']
        jumlah = request.form['jumlah']
        db_buku = get_db()
        db_buku.execute("INSERT INTO buku (judul, jumlah) VALUES (?,?)",
                   (judul, jumlah))
        db_buku.commit()
        return redirect(url_for('buku'))
    return render_template('/buku/tambah.html')

# UPDATE
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    db = get_db()
    if request.method == 'POST':
        nama = request.form['nama']
        nis = request.form['nis']
        db.execute("UPDATE siswa SET nama=?, nis=? WHERE id=?",
                   (nama, nis, id))
        db.commit()
        return redirect(url_for('index'))

    data = db.execute("SELECT * FROM siswa WHERE id=?", (id,)).fetchone()
    return render_template('edit.html', data=data)

@app.route('/edit_buku/<int:id>', methods=['GET', 'POST'])
def edit_buku(id):
    db = get_db()
    if request.method == 'POST':
        judul = request.form['judul']
        jumlah = request.form['jumlah']
        db.execute("UPDATE buku SET judul=?, jumlah=? WHERE id=?",
                   (judul, jumlah, id))
        db.commit()
        return redirect(url_for('buku'))

    data = db.execute("SELECT * FROM buku WHERE id=?", (id,)).fetchone()
    return render_template('/buku/edit.html', data=data)

# DELETE
@app.route('/hapus/<int:id>')
def hapus(id):
    db = get_db()
    db.execute("DELETE FROM siswa WHERE id=?", (id,))
    db.commit()
    return redirect(url_for('index'))

@app.route('/hapus_buku/<int:id>')
def hapus_buku(id):
    db = get_db()
    db.execute("DELETE FROM buku WHERE id=?", (id,))
    db.commit()
    return redirect(url_for('buku'))

if __name__ == '__main__':
    app.run(debug=True)