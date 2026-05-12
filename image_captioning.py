from transformers import pipeline
from PIL import Image

# Load image captioning model
captioner = pipeline("image-to-text")

# Open image
image = Image.open(r"C:\Users\jyosh\OneDrive\Desktop\CODSOFT\sample.jpg")

# Generate caption
result = captioner(image)

# Print caption
print("Generated Caption:")
print(result[0]['generated_text'])