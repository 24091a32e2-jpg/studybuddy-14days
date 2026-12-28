
import time

from langchain_community.document_loaders import WebBaseLoader
from studybuddy.loaders import load_all
from studybuddy.chains import (
    summarise_chain,
    summarise_map_reduce,
)

# Load PDF and TXT files
docs = load_all("data")

print("Total loaded documents:", len(docs))

for doc in docs:
    print("Metadata:", doc.metadata)

# Load web page
web_docs = WebBaseLoader(
    "https://en.wikipedia.org/wiki/Large_language_model"
).load()

print("\nWeb documents:", len(web_docs))
print("Web metadata:", web_docs[0].metadata)

# Stuff summarisation for web page
start = time.perf_counter()

web_summary = summarise_chain.invoke({
    "text": web_docs[0].page_content[:8000]
})

web_time = time.perf_counter() - start

print("\nWEB STUFF SUMMARY:")
print(web_summary)
print("Time taken:", round(web_time, 2), "seconds")

# Map-reduce summarisation for PDF
pdf_docs = [
    doc for doc in docs
    if doc.metadata.get("source", "").lower().endswith(".pdf")
]

if pdf_docs:
    start = time.perf_counter()

    pdf_summary = summarise_map_reduce(pdf_docs)

    pdf_time = time.perf_counter() - start

    print("\nPDF MAP-REDUCE SUMMARY:")
    print(pdf_summary)
    print("Time taken:", round(pdf_time, 2), "seconds")
else:
    print("No PDF found.")
