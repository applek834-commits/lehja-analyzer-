from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch

app = FastAPI()

# Load once, when the server starts
tokenizer = AutoTokenizer.from_pretrained("./roman-urdu-sentiment")
model = AutoModelForSequenceClassification.from_pretrained("./roman-urdu-sentiment")
model.eval()

LABELS = {0: "Negative", 1: "Neutral", 2: "Positive"}


class TextIn(BaseModel):
    text: str


@app.post("/predict")
def predict(data: TextIn):
    inputs = tokenizer(data.text, return_tensors="pt", truncation=True, max_length=128)
    with torch.no_grad():
        probs = torch.softmax(model(**inputs).logits, dim=1)[0]
    i = probs.argmax().item()
    return {"label": LABELS[i], "score": round(probs[i].item(), 4)}


# Must stay last, so it doesn't swallow /predict and /docs
app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")