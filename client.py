import time
import requests
import io
import os

def test_upload(save_mode: bool):
    print(f"\n{'='*50}")
    print(f" กำลังทดสอบโหมดเซฟภาพลงเครื่อง: {save_mode}")
    print(f"{'='*50}")
    
    # สร้างข้อมูลไฟล์จำลอง 14 ไฟล์ (ขนาดไฟล์ละประมาณ 1MB)
    files = []
    dummy_data = os.urandom(1024 * 1024) 
    
    for i in range(14):
        file_obj = io.BytesIO(dummy_data)
        files.append(
            ('images', (f'test_image_{i+1}.jpg', file_obj, 'image/jpeg'))
        )

    # ส่งพารามิเตอร์ save_images ไปใน URL
    url = f"http://127.0.0.1:8000/upload-images/?save_images={str(save_mode).lower()}"

    print(f"กำลังส่งไฟล์ขนาด ~14MB ไปยัง Server...")
    start_time = time.time()
    
    try:
        response = requests.post(url, files=files)
        end_time = time.time()
        
        print(f"\n--- ผลลัพธ์จาก Server ---")
        print(f"Status Code: {response.status_code}")
        print(f"Response JSON: {response.json()}")
        print(f"⏱ เวลาที่ใช้รวมทั้งหมด (Client + Network + Server): {end_time - start_time:.4f} วินาที\n")
        
    except requests.exceptions.ConnectionError:
        print(" Error: ไม่สามารถเชื่อมต่อกับเซิร์ฟเวอร์ได้ ตรวจสอบว่ารัน main.py หรือยัง?")
    except Exception as e:
        print(f" Error occurred: {e}")

if __name__ == "__main__":
    print("เริ่มต้นโปรแกรมทดสอบส่งภาพ...")
    
    # 1. ทดสอบแบบ ไม่เซฟภาพ (แค่รับเข้า Memory แล้วตอบกลับ)
    test_upload(save_mode=False)
    
    # พัก 2 วินาทีเพื่อให้เห็นผลลัพธ์ชัดเจน
    time.sleep(2)
    
    # 2. ทดสอบแบบ เซฟภาพลงเครื่อง (รับเข้า Memory แล้วเขียนลง Harddisk)
    test_upload(save_mode=True)
