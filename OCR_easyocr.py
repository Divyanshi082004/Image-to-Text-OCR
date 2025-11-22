# OCR_easyocr.py
import easyocr
from tkinter import filedialog, Tk, messagebox

def select_image():
    root = Tk()
    root.withdraw()
    file_path = filedialog.askopenfilename(
        title="Select Image",
        filetypes=[("Image Files", "*.png *.jpg *.jpeg *.bmp")]
    )
    return file_path

def image_to_text(image_path):
    reader = easyocr.Reader(['en'])
    results = reader.readtext(image_path)
    if not results:
        return "No text detected in the image."
    text = " ".join([res[1] for res in results])
    return text

if __name__ == "__main__":
    image_path = select_image()
    if image_path:
        extracted_text = image_to_text(image_path)
        print("----- Extracted Text -----")
        print(extracted_text)
        root_popup = Tk()
        root_popup.withdraw()
        messagebox.showinfo("Extracted Text", extracted_text)
    else:
        print("No image selected.")
