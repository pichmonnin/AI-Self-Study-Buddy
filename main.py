import pymupdf
from pathlib import Path
import ollama

MODEL = "qwen3.5-4b-16k:latest"

home_dir = str(Path.home())
file_names = []
folder_path = Path(home_dir + "/Downloads")


def Summarize(text):
    prompt = (
        "Summarize the text below as 3-5 concise bullet points,\n"
        "Rules:\n"
        "- Cover only the main ideas and key facts, including important names, numbers, and dates.\n"
        "- Ignore headers, footers, and page numbers.\n"
        "- Use only information from the text. Do not add anything else.\n"
        "- Output only the bullet points, with no introduction or conclusion.\n"
        "- If the text is empty or has no meaningful content, reply with: (no content)"
        f"<text>\n{text}\n</text>"
    )
    response = ollama.chat(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )
    return response.message.content


try:
    for pdf_names in folder_path.glob("*.pdf"):
        if len(pdf_names.name) < 15 and len(pdf_names.name) > 6:
            file_names.append(pdf_names.name)
            for i in range(len(file_names)):
                doc = pymupdf.open(str(folder_path) + "/" + file_names[i])
                print(
                    f"The file name{file_names[i]}\nThe page lenght are:{doc.page_count}\n"
                )
                for page in doc:
                    print(Summarize(page.get_text()))
finally:
    ollama.generate(model=MODEL, keep_alive=0)
