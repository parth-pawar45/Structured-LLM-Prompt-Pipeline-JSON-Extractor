
# ---------------------------------------
# GEMINI API INTEGRATION
# AI Document Extractor
# ---------------------------------------

import os
import json

from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import build_prompt
from schemas import InvoiceSchema, ResumeSchema


# Load environment variables from .env file.
load_dotenv()


# Read the Gemini API key securely.
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "Gemini API key not found. Please configure it in your .env file."
    )


# Create Gemini API client.
client = genai.Client(api_key=API_KEY)


# Select the Pydantic schema for each document type.
SCHEMA_MAP = {
    "invoice": InvoiceSchema,
    "resume": ResumeSchema
}


def extract_document(document_type: str, document_text: str):
    """
    Extract information from an invoice or resume using Gemini.

    Parameters:
        document_type: invoice or resume
        document_text: Text content of the document

    Returns:
        Validated Python dictionary containing extracted data.
    """

    # Normalize the document type.
    document_type = document_type.lower().strip()

    # Check whether the document type is supported.
    if document_type not in SCHEMA_MAP:
        raise ValueError("Document type must be invoice or resume.")

    # Prevent empty document input.
    if not document_text or not document_text.strip():
        raise ValueError("Document text cannot be empty.")

    # Get the appropriate Pydantic schema.
    selected_schema = SCHEMA_MAP[document_type]

    # Build the prompt using our prompt template.
    prompt = build_prompt(document_type, document_text)

    try:
        # Send the prompt to Google Gemini.
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                temperature=0.1
            )
        )

        # Read the generated response.
        response_text = response.text

        if not response_text:
            raise ValueError("Gemini returned an empty response.")

        # Convert the JSON response into a Python dictionary.
        extracted_data = json.loads(response_text)

        # Validate the extracted data using Pydantic.
        validated_data = selected_schema.model_validate(
            extracted_data
        )

        # Return the validated data as a dictionary.
        return validated_data.model_dump()

    except json.JSONDecodeError as error:
        raise ValueError(
            "Gemini returned invalid JSON."
        ) from error

    except Exception as error:
        raise RuntimeError(
            f"Document extraction failed: {error}"
        ) from error
