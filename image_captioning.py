from transformers import pipeline
from PIL import Image

# Load image captioning model
captioner = pipeline("image-to-text")

# Open image
image = Image.open("sample.jpg")

# Generate caption
result = captioner(image)

# Print caption
print("Generated Caption:")
print(result[0]['generated_text'])