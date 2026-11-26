import io
import numpy as np
from PIL import Image, ImageOps
import tf_keras as keras
from fastapi import FastAPI, UploadFile, File
import uvicorn

app = FastAPI(title="Face Recognition API")

# Загрузка модели и меток классов
MODEL_PATH = "keras_model.h5"
LABELS_PATH = "labels.txt"

model = keras.models.load_model(MODEL_PATH, compile=False)
with open(LABELS_PATH, "r", encoding="utf-8") as f:
    class_names = [line.strip() for line in f.readlines()]

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    contents = await file.read()
    image = Image.open(io.BytesIO(contents)).convert("RGB")
    
    # предобработка Teachable Machine
    size = (224, 224)
    image = ImageOps.fit(image, size, Image.Resampling.LANCZOS)
    image_array = np.asarray(image, dtype=np.float32)
    normalized = (image_array / 127.5) - 1.0
    
    data = np.ndarray(shape=(1, 224, 224, 3), dtype=np.float32)
    data[0] = normalized
    
    # Предсказание
    prediction = model.predict(data, verbose=0)
    index = np.argmax(prediction)
    
    predicted_class = class_names[index]
    confidence = float(prediction[0][index])
    
    return {
        "class": predicted_class,
        "confidence": round(confidence * 100, 2)
    }

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)