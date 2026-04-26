# 1. ใช้ภาพพื้นฐานเป็น Python รุ่นเล็ก (ประหยัดพื้นที่)
FROM python:3.11-slim

# 2. ลงเครื่องมือช่างที่จำเป็น (เหมือนที่คุณทำใน Ubuntu)
RUN apt-get update && apt-get install -y \
    default-libmysqlclient-dev \
    build-essential \
    pkg-config \
    && rm -rf /var/lib/apt/lists/*

# 3. ตั้งโฟลเดอร์ทำงานในกล่อง
WORKDIR /app

# 4. ก๊อปปี้ไฟล์ในเครื่องเราเข้าไปในกล่อง
COPY . .

# 5. ติดตั้ง Library (ไม่ต้องใช้ venv แล้ว เพราะในกล่องนี้แยกส่วนตัวอยู่แล้ว)
RUN pip install --no-cache-dir flask flask-sqlalchemy mysqlclient pymysql pandas matplotlib

# 6. บอกให้รู้ว่าแอปเราใช้ Port 5000
EXPOSE 5000

# 7. สั่งให้รันแอปทันทีที่เปิดกล่อง
CMD ["python", "app.py"]
