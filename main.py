from fastapi import FastAPI, UploadFile, File
import uvicorn

from extractservice import extract_info2
from orc_processor import process_img
from orcservice import extract_info


app = FastAPI(
    title="Medicine OCR Service",
    description="Extract medicine info from package images",
    version="1.0.0"
)

@app.post("/ocr")
async def orc_medicine(file: UploadFile = File(...)):
    image_bytes = await file.read()

    extract_text = process_img(image_bytes)

    text_orc = extract_info(extract_text)

    return text_orc

@app.post("/text")
async def orc_text(file: UploadFile = File(...)):
    image_bytes = await file.read()

    extract_text = process_img(image_bytes)

    jobject = extract_info2(extract_text)

    return jobject


if __name__ == '__main__':
    uvicorn.run("main:app", host = '0.0.0.0', port = 8000, reload=True)

#uvicorn main:app --reload --host 0.0.0.0 --port 8000

