# PDF-File Reformatter / Blank Page Remover

Simple Python CLI tool that removes blank pages from a PDF and writes a new file.

## What It Does

- Reads a PDF file.
- Removes pages where extracted text is empty or whitespace only.
- Saves a new PDF in the same folder as the original file.
- Prints the output path and number of removed pages.

## Requirements

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) (recommended for dependency management and running)

Project dependency:

- `pypdf>=6.9.2`

## Installation

From the project root, install dependencies with:

```bash
uv sync
```

## Usage

Run the script and pass a PDF path (relative or absolute):

```bash
uv run main.py <path-to-pdf>
```

Example:

```bash
uv run main.py ".\test_data\0993_001.pdf"
```

## Output

The processed file is saved next to the input file with this naming pattern:

`<original_name>_no_blank_pages.pdf`

## Notes

- A page is considered blank only if text extraction returns no non-whitespace text. This is done using the tools available in the pypdf-library.
- Pages that look visually blank but contain non-text elements (images, vector shapes, hidden text, scanned content) may not be treated as blank by this logic.

## Error Handling

- If the provided file path does not exist, the script exits with an error message.
