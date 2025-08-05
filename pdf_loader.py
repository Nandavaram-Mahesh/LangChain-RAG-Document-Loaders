from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('F:\LangChain-RAG-Document-Loaders\Autobiography of a YOGI.pdf')

# docs = loader.load()
docs = loader.lazy_load()

# print(len(docs))
for document in docs:
    print(document.page_content)
    break

# print(docs[0].page_content)
# print(docs[1].metadata)