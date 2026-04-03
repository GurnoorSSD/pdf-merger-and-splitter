import PyPDF2
from tkinter import Tk, filedialog, messagebox, Button, Label, Entry

# Function to merge PDFs
def merge_pdfs():
    files = filedialog.askopenfilenames(title="Select PDFs to Merge", filetypes=[("PDF files", "*.pdf")])
    if not files:
        return
    
    pdf_merger = PyPDF2.PdfMerger()
    for file in files:
        pdf_merger.append(file)
    
    save_path = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF files", "*.pdf")])
    if save_path:
        pdf_merger.write(save_path)
        pdf_merger.close()
        messagebox.showinfo("Success", f"PDFs merged into {save_path}")

# Function to split PDF
def split_pdf():
    file = filedialog.askopenfilename(title="Select PDF to Split", filetypes=[("PDF files", "*.pdf")])
    if not file:
        return
    
    try:
        start_page = int(start_entry.get()) - 1
        end_page = int(end_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Please enter valid page numbers")
        return
    
    pdf_reader = PyPDF2.PdfReader(file)
    pdf_writer = PyPDF2.PdfWriter()
    
    if start_page < 0 or end_page > len(pdf_reader.pages) or start_page >= end_page:
        messagebox.showerror("Error", "Invalid page range")
        return
    
    for i in range(start_page, end_page):
        pdf_writer.add_page(pdf_reader.pages[i])
    
    save_path = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF files", "*.pdf")])
    if save_path:
        with open(save_path, "wb") as f:
            pdf_writer.write(f)
        messagebox.showinfo("Success", f"PDF split saved as {save_path}")

# GUI
root = Tk()
root.title("PDF Merger & Splitter")
root.geometry("400x200")

Label(root, text="PDF Splitter - Enter Page Range").pack(pady=5)
start_entry = Entry(root)
start_entry.pack(pady=2)
start_entry.insert(0, "Start Page")
end_entry = Entry(root)
end_entry.pack(pady=2)
end_entry.insert(0, "End Page")

Button(root, text="Merge PDFs", command=merge_pdfs).pack(pady=10)
Button(root, text="Split PDF", command=split_pdf).pack(pady=10)

root.mainloop()
