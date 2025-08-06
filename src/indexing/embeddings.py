# embeddings = HuggingFaceEmbeddings(
#     model_name="emilyalsentzer/Bio_ClinicalBERT"
# )
from langchain_huggingface import HuggingFaceEmbeddings 

class Embeddings:

    def __init__(self,emb_model="emilyalsentzer/Bio_ClinicalBERT"):
        self.model=HuggingFaceEmbeddings(
            model_name=emb_model
        )
        
    def get_model(self):
        return self.model
