import time
import os
from fastapi import FastAPI, UploadFile, File, HTTPException, Query
from typing import List

app = FastAPI(title="Image API Tester")
SAVE_DIR = "saved_images"

# สร้างโฟลเดอร์สำหรับเก็บภาพถ้ายังไม่มี
os.makedirs(SAVE_DIR, exist_ok=True)

@app.post("/upload-images/")
async def upload_images(
    images: List[UploadFile] = File(...),
    # เพิ่ม Query Parameter เพื่อให้เลือกว่าจะเซฟภาพหรือไม่ (ค่าเริ่มต้นคือ False)
    save_images: bool = Query(False, description="Set to True to save images to disk")
):
    # เริ่มจับเวลา
    start_time = time.time()
    
    # เช็คว่าได้ครบ 14 ภาพหรือไม่
    if len(images) != 14:
        raise HTTPException(status_code=400, detail=f"Expected exactly 14 images, but received {len(images)}.")
    
    print(f"\n รับภาพสำเร็จจำนวน: {len(images)} ภาพ (โหมดเซฟภาพ: {save_images})")
    
    total_size = 0
    file_names = []
    
    for i, image in enumerate(images):
        # อ่านข้อมูลภาพเข้า Memory
        content = await image.read()
        total_size += len(content)
        file_names.append(image.filename)
        
        # ถ้าเลือกโหมดเซฟภาพ ให้เขียนข้อมูลที่อ่านมาลงไฟล์
        if save_images:
            # ตั้งชื่อไฟล์ใหม่ป้องกันชื่อซ้ำ
            file_path = os.path.join(SAVE_DIR, f"batch_{int(start_time)}_{i+1}_{image.filename}")
            with open(file_path, "wb") as buffer:
                buffer.write(content)
                
    end_time = time.time()
    elapsed_time = end_time - start_time
    
    print(f" ขนาดรวมของภาพที่ได้รับ: {total_size / (1024 * 1024):.2f} MB")
    print(f" เวลาที่ใช้ในการประมวลผลไฟล์ (Server): {elapsed_time:.4f} วินาที")

    return {
        "message": "Successfully received 14 images.",
        "received_count": len(images),
        "total_size_mb": round(total_size / (1024 * 1024), 2),
        "elapsed_time_server_seconds": round(elapsed_time, 4),
        "saved_to_disk": save_images,
        "status": "success"
    }

if __name__ == "__main__":
    import uvicorn
    print("Starting Server on http://127.0.0.1:8000")
    uvicorn.run(app, host="0.0.0.0", port=8000)
