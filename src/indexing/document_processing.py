
# Read dir-> split docs->create chunks
from langchain_community.document_loaders import DirectoryLoader,PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter


class DocumentProcessor:
    def __init__(self,DATA_PATH):
        self.data_path=DATA_PATH
        self.chunks=self._generate_chunks()
    def _load_data(self):
        print("Reading data from ",self.data_path)
        loader=DirectoryLoader(self.data_path, glob="*.pdf",loader_cls=PyPDFLoader)
        docs=loader.load()
        return docs
    def _generate_chunks(self):
    
        splitter=RecursiveCharacterTextSplitter(chunk_size=2000,chunk_overlap=200)
        chunks=splitter.split_documents(self._load_data())
        return chunks
    def __len__(self):
        return len(self.chunks)
