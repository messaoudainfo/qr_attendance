from flask import Flask, render_template
from models import db, User, Institution, Attendance
from datetime import date, time
import os, qrcode

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

# 🔧 إنشاء قاعدة البيانات وإضافة بيانات أولية
with app.app_context():
    db.create_all()

    if not Institution.query.first():
        inst = Institution(name="مؤسسة النجاح", address="المدية", email="admin@najah.dz", phone="026123456")
        db.session.add(inst)
        db.session.commit()

        user = User(full_name="أيوب بن عيسى", email="ayoub@example.com", institution_id=inst.id)
        db.session.add(user)
        db.session.commit()

        # توليد QR Code
        qr_path = f"static/qrcodes/user_{user.id}.png"
        os.makedirs("static/qrcodes", exist_ok=True)
        img = qrcode.make(str(user.id))
        img.save(qr_path)
        user.qr_code = qr_path
        db.session.commit()

# ✅ دالة عرض المستخدمين
@app.route('/')
def index():
    users = User.query.all()
    return render_template('index.html', users=users)
@app.route('/scan')
def index():
    return render_template('scan.html')

# ✅ دالة تسجيل الحضور
@app.route('/mark_attendance/<int:user_id>')
def mark_attendance(user_id):
    attendance = Attendance(user_id=user_id, date=date.today(), time=time(8, 30))
    db.session.add(attendance)
    db.session.commit()
    return f"✅ تم تسجيل الحضور للمستخدم رقم {user_id}"

# ✅
if __name__ == 'main':
    app.run(debug=True)