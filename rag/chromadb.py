__import__('pysqlite3')
import sys
sys.modules['sqlite3'] = sys.modules.pop('pysqlite3')

import chromadb
#from chromadb.config import Settings


client = chromadb.Client(chromadb.config.Settings(persist_directory="db/"))
collection = chroma_client.create_collection(name="my_collection")

collection.add(
    documents=[
        "My name is anthony gonsalves",
        " jeans"
    ],
    ids=["id1", "id2"]
)

results = collection.query(
    query_texts=["what is your name"], # Chroma will embed this for you
    n_results=1 # how many results to return
)

print(results)