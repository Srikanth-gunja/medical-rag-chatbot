
from langchain.schema.runnable import RunnablePassthrough
from src.config.config import PROMPT
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain.prompts import PromptTemplate
from pinecone import Pinecone
import os

from langchain_pinecone import PineconeVectorStore
from pinecone import Pinecone
from src.indexing.embeddings import Embeddings

from dotenv import load_dotenv
load_dotenv()




PINECONE_API_KEY = os.environ.get('PINECONE_API_KEY')



class ChatBot:
    def __init__(self):
        self.emb_model=Embeddings().model
        self.prompt=PromptTemplate(template=PROMPT,input_variables=['patient_query','retrieved_chunks'])
        self.llm=None
        self.vector_store=None
        self.retrevier=None 
        self.chain=None


    def _init_llm(self):
        # print('Creating LLM')
        self.llm=ChatGoogleGenerativeAI(model='gemini-2.5-pro')

    def _init_pinecone(self):
        pc = Pinecone(api_key=PINECONE_API_KEY)
        index = pc.Index("medical-rag")
        print(index.describe_index_stats())
        self.vector_store = PineconeVectorStore(index=index, embedding=self.emb_model)

    def _init_retrevier(self):

        if self.vector_store:
            self.retrevier=self.vector_store.as_retriever(search_type='mmr',search_kwargs={
                'k':10
            }
            )
    def _initilize_chat_bot(self):
        self._init_llm()
        self._init_pinecone()
        self._init_retrevier()
        self.get_chain()

    def get_chain(self):
        self.chain = (
         {
            "retrieved_chunks": self.retrevier,
            "patient_query": RunnablePassthrough(),
            }
            | self.prompt
            | self.llm
            | StrOutputParser()
        )
    def generate_res(self,query):
        return self.chain.invoke(query)