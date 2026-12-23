# PROMPT TEMPLATES
# AI Document Extractor

# Few-shot example for invoice extraction.
INVOICE_EXAMPLE = """
Example Input:
Invoice No: INV-101
Customer: Rahul Sharma
Date: 20-12-2026
Laptop - Quantity: 1, Price: 50000
GST: 9000
Total: 59000

Example Output:
{
    "invoice_number": "INV-101",
    "customer_name": "Rahul Sharma",
    "invoice_date": "20-12-2026",
    "total_amount": 59000,
    "gst_amount": 9000,
    "items": [
        {
            "item_name": "Laptop",
            "quantity": 1,
            "price": 50000
        }
    ]
}
"""


# Few-shot example for resume extraction.
RESUME_EXAMPLE = """
Example Input:
Name: Amit Patil
Email: amit@example.com
Phone: 9876543210
Skills: Python, SQL, HTML
Education: BSc Information Technology
Experience: Python Developer Intern

Example Output:
{
    "full_name": "Amit Patil",
    "email": "amit@example.com",
    "phone": "9876543210",
    "skills": ["Python", "SQL", "HTML"],
    "education": ["BSc Information Technology"],
    "experience": ["Python Developer Intern"]
}
"""


# ---------------------------------------
# PARAMETERIZED PROMPT FUNCTION
# ---------------------------------------

def build_prompt(document_type: str, document_text: str) -> str:
    """
    Creates a prompt based on the selected document type.

    Parameters:
        document_type: invoice or resume
        document_text: Text extracted from the document

    Returns:
        Complete prompt for the Gemini API
    """

    # Select the correct schema and example.
    if document_type.lower() == "invoice":
        example = INVOICE_EXAMPLE
        schema_name = "InvoiceSchema"

    elif document_type.lower() == "resume":
        example = RESUME_EXAMPLE
        schema_name = "ResumeSchema"

    else:
        raise ValueError("Document type must be invoice or resume.")

    # Build the final prompt.
    prompt = f"""
You are an AI document information extraction assistant.

TASK:
Extract accurate information from the given document.

DOCUMENT TYPE:
{document_type}

OUTPUT SCHEMA:
{schema_name}

RULES:
1. Extract only information available in the document.
2. Never invent or assume missing information.
3. Use null for missing optional fields.
4. Use an empty list when no list information is available.
5. Preserve the original meaning of the information.
6. Return valid JSON only.
7. Do not include Markdown or explanations.
8. Follow the required output structure.
9. For resumes, use "full_name" as the candidate's name field.

FEW-SHOT EXAMPLE:
{example}

DOCUMENT TO ANALYZE:
{document_text}

Return the extracted information as JSON.
"""

    return prompt
