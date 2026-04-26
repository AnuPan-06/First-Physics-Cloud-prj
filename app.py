from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text  # <--- ต้องมีบรรทัดนี้
import pandas as pd
import matplotlib.pyplot as plt
import io
import base64

app = Flask(__name__)

# แก้ไข URI ให้ถูกต้อง (ระบุพอร์ต 3306 และชื่อ Database ท้ายสุด)
# รูปแบบ: mysql://user:password@endpoint:3306/mysql
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://admin:Anuwatpan0606@my-first-db.c9ykko2kavoe.ap-southeast-2.rds.amazonaws.com:3306/My_db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


@app.route('/')
def home():
    return "<h1>Server is Running!</h1><p>Use /save/sensor/value to save data.</p>"
@app.route('/save/<sensor_name>/<float:value>')


def save_data(sensor_name, value):
    try:
        # 1. สร้างตารางถ้ายังไม่มี (เหมือนสร้างไฟล์ CSV เก็บผลการทดลอง)
        db.session.execute(text("CREATE TABLE IF NOT EXISTS physics_labs (id INT AUTO_INCREMENT PRIMARY KEY, sensor_name VARCHAR(50), value FLOAT, timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP);"))
        
        # 2. บันทึกข้อมูลที่ส่งมาทาง URL
        query = text("INSERT INTO physics_labs (sensor_name, value) VALUES (:name, :val)")
        db.session.execute(query, {"name": sensor_name, "val": value})
        db.session.commit() # สำคัญมาก! ต้อง Commit เพื่อยืนยันการบันทึก
        
        return f"<h1>Success!</h1><p>Saved {sensor_name}: {value} to RDS</p>"
    except Exception as e:
        return f"<h1>Error</h1><p>{str(e)}</p>"


@app.route('/dashboard')
def dashboard():
    try:
        # 1. ดึงข้อมูลจาก RDS มาใส่ใน Pandas DataFrame
        query = text("SELECT timestamp, value FROM physics_labs ORDER BY timestamp DESC LIMIT 20")
        with db.engine.connect() as conn:
            df = pd.read_sql(query, conn)

        if df.empty:
            return "<h1>No data available.</h1>"

        # 2. วาดกราฟด้วย Matplotlib
        plt.figure(figsize=(10, 5))
        plt.plot(df['timestamp'], df['value'], marker='o', linestyle='-', color='b')
        plt.title('Physics Sensor Data (Last 20 Readings)')
        plt.xlabel('Time')
        plt.ylabel('Value')
        plt.xticks(rotation=45)
        plt.tight_layout()

        # 3. แปลงรูปกราฟเป็นรหัส (Base64) เพื่อส่งไปโชว์บน HTML
        img = io.BytesIO()
        plt.savefig(img, format='png')
        img.seek(0)
        plot_url = base64.b64encode(img.getvalue()).decode('utf8')

        return f'<h1>Data Dashboard</h1><img src="data:image/png;base64,{plot_url}">'
    
    except Exception as e:
        return str(e)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
