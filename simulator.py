import requests
import time
import random
import math

# เปลี่ยน [PUBLIC_IP] เป็น IP ของ EC2 ของคุณ
TARGET_URL = "http://13.239.64.134:5000/save"

print("🚀 Sensor Simulator Started...")

degree = 0
try:
    while True:
        # จำลองค่า Sine Wave (เหมือนแรงดันไฟฟ้าสลับ หรือการแกว่งของลูกตุ้ม)
        # สูตร: value = 220 + 10 * sin(rad)
        value = round(220 + 10 * math.sin(math.radians(degree)), 2)
        sensor_name = "Voltage_Sensor_A"

        # ยิงข้อมูลไปที่ Flask API ที่เราทำไว้เมื่อวาน
        url = f"{TARGET_URL}/{sensor_name}/{value}"
        try:
            response = requests.get(url)
            if response.status_code == 200:
                print(f"✅ Sent: {sensor_name} = {value} V")
            else:
                print(f"❌ Error: {response.status_code}")
        except Exception as e:
            print(f"⚠️ Connection Failed: {e}")

        # เพิ่มองศาและหน่วงเวลา 5 วินาที
        degree += 15
        time.sleep(5) 

except KeyboardInterrupt:
    print("\n🛑 Simulator Stopped.")
