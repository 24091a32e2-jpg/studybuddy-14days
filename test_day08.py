
from studybuddy.loaders import load_all
from studybuddy.chains import (
    summarise_documents,
    summarise_map_reduce,
)

docs = load_all("data")

print("\nTOTAL DOCUMENTS:", len(docs))

print("\nDOCUMENT METADATA:")
for doc in docs:
    print(doc.metadata)

pdf_docs = [
    doc for doc in docs
    if doc.metadata.get("source", "").lower().endswith(".pdf")
]

txt_docs = [
    doc for doc in docs
    if doc.metadata.get("source", "").lower().endswith(".txt")
]

if pdf_docs:
    print("\nPDF MAP-REDUCE SUMMARY:")
    print(summarise_map_reduce(pdf_docs))

if txt_docs:
    print("\nTEXT STUFF SUMMARY:")
    print(summarise_documents(txt_docs))
