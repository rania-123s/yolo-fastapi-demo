import base64
import os
from functools import lru_cache
from io import BytesIO

from fastapi import FastAPI, File, HTTPException, Query, UploadFile
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image, UnidentifiedImageError
from ultralytics import YOLO


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")
MODEL_PATH = os.getenv("YOLO_MODEL", "yolo11n.pt")

app = FastAPI(
    title="API de detection d'objets - YOLO + FastAPI",
    description="Demo de stage: upload d'image, inference YOLO, retour JSON et image annotee.",
    version="1.0.0",
)

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")



# Allow CORS for demo purposes (adjust origins for production)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@lru_cache(maxsize=1)
def get_model() -> YOLO:
    return YOLO(MODEL_PATH)


@app.get("/")
def index() -> FileResponse:
    return FileResponse(os.path.join(STATIC_DIR, "index.html"))


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "model": MODEL_PATH}


@app.post("/predict")
async def predict(
    file: UploadFile = File(...),
    confidence: float = Query(0.25, ge=0.01, le=1.0),
    image_size: int = Query(640, ge=320, le=1280),
) -> dict:
    if file.content_type and not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Le fichier doit etre une image.")

    contents = await file.read()
    if not contents:
        raise HTTPException(status_code=400, detail="Le fichier image est vide.")

    try:
        image = Image.open(BytesIO(contents)).convert("RGB")
    except UnidentifiedImageError as exc:
        raise HTTPException(status_code=400, detail="Image invalide ou non lisible.") from exc

    model = get_model()
    results = model.predict(image, conf=confidence, imgsz=image_size, verbose=False)
    result = results[0]

    detections = []
    for box in result.boxes:
        class_id = int(box.cls[0])
        detections.append(
            {
                "class_id": class_id,
                "class_name": result.names[class_id],
                "confidence": round(float(box.conf[0]), 4),
                "bbox_xyxy": [round(float(value), 2) for value in box.xyxy[0].tolist()],
            }
        )

    annotated_image = result.plot(pil=True)
    buffer = BytesIO()
    annotated_image.save(buffer, format="JPEG", quality=90)
    encoded = base64.b64encode(buffer.getvalue()).decode("ascii")

    return {
        "filename": file.filename,
        "model": MODEL_PATH,
        "image_size": {"width": image.width, "height": image.height},
        "count": len(detections),
        "detections": detections,
        "annotated_image": f"data:image/jpeg;base64,{encoded}",
    }
