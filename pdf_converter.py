import ctypes
import os

from pdf2image import convert_from_path
from PIL import Image as PILImage
from tkinter import *
from tkinter import ttk, messagebox, filedialog

POPPLER_PATH = None

MODE_PDF2IMG = "PDF → JPG"
MODE_IMG2PDF = "Images → PDF"


try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)  
except Exception:
    try:
        ctypes.windll.user32.SetProcessDPIAware()  
    except Exception:
        pass  # non-Windows system or API unavailable - keep default behaviour


def pdf2img(pdf_path):
    if not os.path.isfile(pdf_path):
        raise FileNotFoundError("PDF file not found!")

    images = convert_from_path(pdf_path, poppler_path=POPPLER_PATH)

    # Output folder next to the PDF, named after the file, e.g. "MY_FILE_imgs"
    name = os.path.splitext(os.path.basename(pdf_path))[0]
    directory = os.path.join(os.path.dirname(os.path.abspath(pdf_path)), f"{name}_imgs")
    os.makedirs(directory, exist_ok=True)

    for i, image in enumerate(images, start=1):
        image.save(os.path.join(directory, f"page_{i}.jpg"), "JPEG")

    return f"Saved {len(images)} page(s) in folder:\n{directory}"


def img2pdf(image_paths):
    if not image_paths:
        raise FileNotFoundError("No images selected!")
    for path in image_paths:
        if not os.path.isfile(path):
            raise FileNotFoundError(f"File not found:\n{path}")

    output_file = filedialog.asksaveasfilename(
        title="Save PDF as",
        defaultextension=".pdf",
        filetypes=[("PDF file", "*.pdf")],
        initialdir=os.path.dirname(image_paths[0]),
        initialfile="merged.pdf",
    )
    if not output_file:
        return None  # user cancelled saving

    # PDF doesn't support transparency, so convert images to RGB
    images = [PILImage.open(path).convert("RGB") for path in image_paths]
    images[0].save(output_file, "PDF", save_all=True, append_images=images[1:])

    return f"Created PDF from {len(images)} image(s):\n{output_file}"


def select_files():
    if mode.get() == MODE_PDF2IMG:
        pdf_path = filedialog.askopenfilename(
            title="Select PDF file", filetypes=[("PDF files", "*.pdf")]
        )
        if pdf_path:
            e1.delete(0, END)
            e1.insert(0, pdf_path)
    else:
        image_paths = filedialog.askopenfilenames(
            title="Select images (order = page order)",
            filetypes=[("Images", "*.jpg *.jpeg *.png *.bmp *.tif *.tiff *.webp")],
        )
        if image_paths:
            e1.delete(0, END)
            e1.insert(0, ";".join(image_paths))


def change_mode(event=None):
    e1.delete(0, END)
    if mode.get() == MODE_PDF2IMG:
        label.config(text="PDF file:")
    else:
        label.config(text="Images (separated by ;):")


def convert():
    text = e1.get().strip().strip('"')
    try:
        if mode.get() == MODE_PDF2IMG:
            result = pdf2img(text)
        else:
            paths = [p.strip().strip('"') for p in text.split(";") if p.strip()]
            result = img2pdf(paths)
    except FileNotFoundError as e:
        messagebox.showwarning("Result", str(e))
    except Exception as e:
        messagebox.showerror("Error", f"Error: {e}")
    else:
        if result:
            messagebox.showinfo("Result", "Conversion complete!\n\n" + result)


master = Tk()
master.title("PDF ⇄ JPG Converter")
master.resizable(False, False)

scale = master.winfo_fpixels("1i") / 96


def px(n):
    """Convert a pixel value 'as at 100%' to the current screen scaling."""
    return int(round(n * scale))


Label(master, text="Mode:").grid(row=0, column=0, sticky=W, padx=px(5), pady=px(5))
mode = ttk.Combobox(master, values=[MODE_PDF2IMG, MODE_IMG2PDF], state="readonly", width=25)
mode.current(0)
mode.grid(row=0, column=1, sticky=W, padx=px(5), pady=px(5))
mode.bind("<<ComboboxSelected>>", change_mode)

label = Label(master, text="PDF file:")
label.grid(row=1, column=0, sticky=W, padx=px(5), pady=px(5))

e1 = Entry(master, width=50)
e1.grid(row=1, column=1, padx=px(5), pady=px(5))

Button(master, text="Browse…", command=select_files).grid(row=1, column=2, padx=px(5), pady=px(5))
Button(master, text="Convert", command=convert, width=15).grid(row=2, column=1, pady=px(10))

mainloop()
