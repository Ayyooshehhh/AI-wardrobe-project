from transformers import pipeline

model = pipeline("zero-shot-image-classification", model="patrickjohncyh/fashion-clip")

LABELS = {"a top, shirt or t-shirt": "tops",
          "pants, jeans, shorts or a skirt": "bottoms",
          "shoes, sandals or boots": "footwear",
          "a jacket or coat": "outerwear"}

# Return the predicted category and the confidence for one photo
def predict_category(image):
    best = model(image, candidate_labels=list(LABELS))[0]
    return LABELS[best["label"]], round(best["score"], 3)
