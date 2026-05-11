import re
import pdfplumber
import sys

# Matches lines like "Job Title - Company   Mon YYYY - Mon YYYY"
JOB_TITLE_RE = re.compile(r".+\s+(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+\d{4}\s+-\s+(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+\d{4}$")

def extract_experience(pdf_path: str) -> str:
    with pdfplumber.open(pdf_path) as pdf:
        lines = []
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                lines.extend(text.splitlines())

    in_experience = False
    result = []

    for line in lines:
        stripped = line.strip()

        if stripped == "Professional Experience":
            in_experience = True
            result.append("# Professional Experience")
            continue

        if in_experience and stripped in ("Education", "Skills"):
            break

        if in_experience:
            if JOB_TITLE_RE.match(stripped):
                result.append(f"\n## {stripped}")
            elif stripped.startswith("●"):
                result.append("- " + stripped[1:].strip())
            else:
                result.append(stripped)

    return "\n".join(result)


if __name__ == "__main__":
    pdf_path = sys.argv[1] if len(sys.argv) > 1 else "resume.pdf"
    output = extract_experience(pdf_path)
    with open("result.md", "w") as f:
        f.write(output)
    print("Written to result.md")
