from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import func

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
db = SQLAlchemy(app)

# Model database
class Penjualan(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    tanggal = db.Column(db.String(20), nullable=False)
    total = db.Column(db.Integer, nullable=False)

def get_total_penjualan():
    total = db.session.query(func.sum(Penjualan.total)).scalar()
    return total or 0

@app.route('/')
def dashboard():
    total_penjualan = get_total_penjualan()
    return render_template('dashboard.html', total_penjualan=total_penjualan)

@app.route('/tambah_dummy')
def tambah_dummy():
    data = Penjualan(tanggal="2025-05-19", total=100000)
    db.session.add(data)
    db.session.commit()
    return "Data dummy ditambahkan!"

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
