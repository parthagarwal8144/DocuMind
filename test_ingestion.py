
from app.services.ingestion import extract_text_from_pdf

# Open the PDF in binary read mode
with open("sample.pdf", "rb") as pdf_file:

    # Extract text from the PDF
    extracted_text = extract_text_from_pdf(pdf_file)

# Display the extracted text
print("PDF TEXT EXTRACTION RESULT")
print("---------------------------")

print(extracted_text)

# Display the total number of characters
print("\nTotal characters extracted:", len(extracted_text))
