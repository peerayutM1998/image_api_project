import time
import os
from fastapi import FastAPI, UploadFile, File, Form, Query
import uvicorn

app = FastAPI(title="DA Custom Step API Tester")
SAVE_DIR = "saved_images"

# สร้างโฟลเดอร์สำหรับเก็บภาพถ้ายังไม่มี
os.makedirs(SAVE_DIR, exist_ok=True)

@app.post("/upload/")
async def upload_image(
    # รับไฟล์ภาพ 1 ไฟล์ (ชื่อฟิลด์ต้องตรงกับใน C#: "file")
    file: UploadFile = File(...),
    # รับค่า cam และ index เป็น Form Data (ชื่อฟิลด์ต้องตรงกับใน C#)
    cam: str = Form(default="unknown"),
    index: int = Form(default=0),
    # Query Parameter เพื่อให้เลือกว่าจะเซฟภาพหรือไม่
    save_images: bool = Query(False, description="Set to True to save images to disk")
):
    # เริ่มจับเวลา
    start_time = time.time()
    
    # อ่านข้อมูลภาพเข้า Memory
    content = await file.read()
    file_size_kb = len(content) / 1024

    print(f"\n📩 [รับข้อมูล] Cam: {cam} | Index: {index} | ไฟล์: {file.filename} ({file_size_kb:.2f} KB)")
    
    saved_path = None
    # ถ้าเลือกโหมดเซฟภาพ ให้เขียนข้อมูลที่อ่านมาลงไฟล์
    if save_images:
        
        new_filename = f"{cam}_idx{index}_{file.filename}"
        file_path = os.path.join(SAVE_DIR, new_filename)
        with open(file_path, "wb") as buffer:
            buffer.write(content)
        saved_path = file_path
        print(f"💾 เซฟไฟล์สำเร็จ: {saved_path}")
                
    end_time = time.time()
    elapsed_time = end_time - start_time
    
    # ส่ง Response กลับไปให้ C# (ข้อมูลนี้จะไปอยู่ในตัวแปร _responseText)
    return {
        "message": "Successfully received image from Design Assistant.",
        "cam": cam,
        "index": index,
        "filename": file.filename,
        "size_kb": round(file_size_kb, 2),
        "elapsed_time_server_seconds": round(elapsed_time, 4),
        "saved_to_disk": save_images,
        "status": "success"
    }

if __name__ == "__main__":
    print("Starting Server on http://127.0.0.1:8000")
    print("URL ที่ต้องนำไปใส่ในโปรแกรม DA คือ: http://127.0.0.1:8000/upload/")
    print("ถ้าต้องการให้เซฟภาพลงเครื่องด้วย ให้ใช้: http://127.0.0.1:8000/upload/?save_images=true")
    print("-" * 50)
    uvicorn.run(app, host="0.0.0.0", port=8000)