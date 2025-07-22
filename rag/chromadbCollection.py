#https://medium.com/@pierrelouislet/getting-started-with-chroma-db-a-beginners-tutorial-6efa32300902
__import__('pysqlite3')
import sys
sys.modules['sqlite3'] = sys.modules.pop('pysqlite3')

import chromadb
#from chromadb.config import Settings


#client = chromadb.Client(chromadb.config.Settings(persist_directory="db/"))
client = chromadb.PersistentClient(path="db/") 
#collection = client.create_collection(name="my_collection")
collection = client.get_or_create_collection(name="my_collection")

collection.add(
    documents=[
        "My name is Taco Wang",
        " jeans"
    ],
    ids=["id1", "id2"]
)

results = collection.query(
    query_texts=["what is your name"], # Chroma will embed this for you
    n_results=1 # how many results to return
)

print(results)
print('doc count:',collection.count())
print('collections:',client.list_collections())
