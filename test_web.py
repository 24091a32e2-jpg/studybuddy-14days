
from langchain_community.document_loaders import WebBaseLoader
from studybuddy.chains import summarise_chain

url = "https://en.wikipedia.org/wiki/Large_language_model"

web_docs = WebBaseLoader(url).load()

print("Number of web documents:", len(web_docs))
print("Web metadata:", web_docs[0].metadata)

web_text = web_docs[0].page_content[:8000]

print("\nWEB PAGE STUFF SUMMARY:")
print(summarise_chain.invoke({"text": web_text}))
