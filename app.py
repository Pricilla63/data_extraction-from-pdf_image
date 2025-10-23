import fitz  # PyMuPDF
import pytesseract
from PIL import Image
import os

# 👇 Change this path if Tesseract is installed elsewhere
pytesseract.pytesseract.tesseract_cmd = r"C:\Users\LDNA40063\AppData\Local\Programs\Tesseract-OCR\tesseract.exe"

def pdf_to_images(pdf_path, output_folder):
    """Convert each page of the PDF to images and save them."""
    doc = fitz.open(pdf_path)
    image_paths = []

    for i, page in enumerate(doc):
        # Render page as image
        pix = page.get_pixmap(dpi=200)
        image_path = os.path.join(output_folder, f"page_{i+1}.png")
        pix.save(image_path)
        image_paths.append(image_path)
        print(f"✅ Saved: {image_path}")
    
    return image_paths


def extract_text_from_images(image_paths):
    """Extract text from a list of image paths using OCR."""
    all_text = ""
    for img_path in image_paths:
        print(f"🔍 Extracting text from {img_path}...")
        text = pytesseract.image_to_string(Image.open(img_path))
        all_text += f"\n\n--- Page: {img_path} ---\n{text}"
    return all_text


def main():
    pdf_path = input("Enter the path to the PDF file: ").strip()
    output_folder = os.path.dirname(pdf_path)  # same folder

    # Convert PDF to images
    image_paths = pdf_to_images(pdf_path, output_folder)

    # Extract text from the images
    extracted_text = extract_text_from_images(image_paths)

    # Save the extracted text to a .txt file
    output_text_path = os.path.join(output_folder, "extracted_text.txt")
    with open(output_text_path, "w", encoding="utf-8") as f:
        f.write(extracted_text)

    print(f"\n🎉 Extraction complete! Text saved at:\n{output_text_path}")


if __name__ == "__main__":
    main()
