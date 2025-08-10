__import__('pysqlite3')
import sys
sys.modules['sqlite3'] = sys.modules.pop('pysqlite3')

import chromadb
#from chromadb.config import Settings


client = chromadb.Client(chromadb.config.Settings(persist_directory="db/"))
collection = client.create_collection(name="my_collection")


user_input="what is your name"
collection.add(
    documents=[
        "My name is Taco Wang",
        " jeans"
    ],
    ids=["id1", "id2"]
)

results = collection.query(
    query_texts=[user_input], # Chroma will embed this for you
    n_results=1 # how many results to return
)

print(results)

#import tensorflow as tf
from tensorflow import keras
import keras_nlp
import os
import string
import warnings
warnings.filterwarnings('ignore')
import tensorflow as tf
tf.config.set_visible_devices([], 'GPU')
    # Now, TensorFlow will only use the CPU
os.environ["CUDA_VISIBLE_DEVICES"]=""

try:
    # Disable all GPUS
            tf.config.set_visible_devices([], 'GPU')
            visible_devices = tf.config.get_visible_devices()
            for device in visible_devices:
                assert device.device_type != 'GPU'
except:
    # Invalid device or cannot modify virtual devices once initialized.
           pass

os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'

llm = keras_nlp.models.Phi3CausalLM.from_preset("phi3_mini_4k_instruct_en")
print(llm.backbone.summary())

llm.backbone.save("llm.h5")

prompt = ""
#Recommended answer: {results}
#User input: {user_input} 
# Answer the question from the user input."""

prompt=prompt.format(user_input=user_input, result=result)
print ("prompt: ", prompt)
with tf.device('CPU: 0'): #Force on CPU for both apple silicon and low GPU mem configurations
         inference = llm.generate(prompt, max_length = 100)
         print(inference)
