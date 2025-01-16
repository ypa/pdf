from functools import partial
from .pinecone import build_retriever

retriever_map = {
    "pinecone_1": partial(build_retriever, k=1), # pinecone retriever that fetchs top 1 doc
    "pinecone_2": partial(build_retriever, k=2), # pinecone retriever that fetchs top 2 docs
    "pinecone_3": partial(build_retriever, k=3) # pinecone retriever that fetchs top 3 docs
}
