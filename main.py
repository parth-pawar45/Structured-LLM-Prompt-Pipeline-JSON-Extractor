# MAIN EXECUTION SCRIPT
# AI Document Extractor
import json

from llm_pipeline import extract_document


def main():
    """Run document extraction from the terminal."""

    print("\n===== AI DOCUMENT EXTRACTOR =====")

    # Ask the user to select document type.
    print("\n1. Invoice Extraction")
    print("2. Resume Extraction")

    choice = input("\nSelect an option (1 or 2): ").strip()

    if choice == "1":
        document_type = "invoice"

    elif choice == "2":
        document_type = "resume"

    else:
        print("Invalid selection.")
        return

    # Accept document text from the user.
    print("\nEnter your document text.")
    print("Type END on a new line when finished.\n")

    lines = []

    while True:
        line = input()

        if line.strip().upper() == "END":
            break

        lines.append(line)

    document_text = "\n".join(lines)

    if not document_text.strip():
        print("Error: Document text cannot be empty.")
        return

    try:
        # Extract and validate document information.
        print("\nProcessing document...")

        result = extract_document(
            document_type,
            document_text
        )

        # Display formatted JSON output.
        print("\n===== EXTRACTED JSON =====")

        print(json.dumps(result, indent=4))

        # Save the extracted information.
        filename = f"{document_type}_output.json"

        with open(filename, "w", encoding="utf-8") as file:
            json.dump(result, file, indent=4, ensure_ascii=False)

        print(f"\nResult saved successfully: {filename}")

    except Exception as error:
        print(f"\nExtraction failed: {error}")


if __name__ == "__main__":
    main()
