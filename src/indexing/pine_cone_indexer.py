

# DocumnetParser->chunks->emb->store vectors
import sys
import os

# Go up one directory from notebook/ to project root
sys.path.append(os.path.abspath(os.path.join(os.getcwd(), "..")))
from document_processing import DocumentProcessor
from config.config import DATA_PATH
import os
from embeddings import Embeddings

PINECONE_API_KEY=os.getenv('PINECONE_API_KEY')

def get_chunks():

    print('Getting Chunks')
    doc=DocumentProcessor(DATA_PATH)
    print('Successfully created chunks')
    return doc.chunks
from dotenv import load_dotenv
load_dotenv()


from pinecone import Pinecone

pc = Pinecone(api_key=PINECONE_API_KEY)

index_name = "medical-rag"  # change if desired


index = pc.Index(index_name)

from langchain_pinecone import PineconeVectorStore

vector_store = PineconeVectorStore(index=index, embedding=Embeddings().model)

vector_store.add_documents(get_chunks())


    