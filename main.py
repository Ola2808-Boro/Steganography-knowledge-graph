from dotenv import load_dotenv
import os
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_community.document_loaders import PyPDFLoader
from langchain_experimental.graph_transformers import LLMGraphTransformer
load_dotenv()

llama_endpoint = HuggingFaceEndpoint(
  repo_id="meta-llama/Llama-3.1-8B-Instruct",
  temperature=0.1,
  huggingfacehub_api_token =os.getenv('KRAI_HUGGING_FACE_TOKEN')
)
llm = LLMGraphTransformer(llm=llama_endpoint)
document=PyPDFLoader()
# result = llm.invoke("What is the capital of India? Just give me the name of the city.")
data = llm.aconvert_to_graph_documents()
print(data)
# print(result.content)