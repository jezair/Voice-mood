from transformers import pipeline

classifier = pipeline("text-classification", model="unitary/toxic-bert")

def classify_toxicity(text: str) -> dict:
    result = classifier(text)[0]
    return {
        "label": result["label"],
        "score": round(result["score"], 4),
        "is_toxic": result["label"].lower() == "toxic"
    }
