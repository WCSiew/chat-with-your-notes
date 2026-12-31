import sys
import os
import pypdf

# load pdf function
def load_pdf(file_path: str) -> list[dict]:
    reader = pypdf.PdfReader(file_path)
    filename = os.path.basename(file_path)

    pages = []

    for page_num, page in enumerate(reader.pages, start=1):
        text = (page.extract_text() or " ").strip()
        if not text:
            continue
        
        pages.append({"text": text, "source": filename, "page": page_num})
   

    return pages

def chunk_documents(pages: list[dict], chunk_size: int=800, chunk_overlap: int=150) -> list[dict]:
    if chunk_size <=0 or chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError("chunk_overlap must be less than chunk_size")

    chunks = []
    step = chunk_size - chunk_overlap

    for page in pages:
        text = page["text"]

        for chunk_index, start in enumerate(range(0, len(text), step)):
            chunk_text = text[start:start + chunk_size].strip()
            if chunk_text:
                chunks.append({
                    "text": chunk_text,
                    "source": page["source"],
                    "page": page["page"],
                    "chunk_id": len(chunks)
                })
            
            if start + chunk_size >= len(text):
                break

    return chunks

if __name__ == "__main__":
    pages = load_pdf("./data/test.pdf")
    chunks = chunk_documents(pages, chunk_size=1024, chunk_overlap=200)
    print(f"Loaded {len(pages)} pages -> {len(chunks)} chunks")

    if len(chunks) >= 2:
        print(f"\n--- End of Chunk 0 (page {chunks[0]['page']}) ---")
        print(chunks[0]["text"][-200:])
        print(f"\n--- Start of Chunk 1 (page {chunks[1]['page']}) ---")
        print(chunks[1]["text"][:200])