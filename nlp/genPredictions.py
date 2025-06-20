
from buildNeuralNetwork import *
from vectorizeData import * 
from buildVocab import *
from prepData import *

#Imports
from keras.models import Sequential, Model
from keras.layers import Embedding
from keras.layers import Input, Activation, Dense, Permute, Dropout, add, dot, concatenate, LSTM


#model_L = Model([input_sequence,question], answer)
model.load_weights('Z_chatbot_100_epochs.h5')
print(model.summary())

#Lets check out the predictions on the test set:
#These are just probabilities for every single word on the vocab
#pred_results = model.predict(([inputs_test,questions_test]))
#val_max = np.argmax(pred_results[0])
my_story = 'Sandra picked up the milk . Mary travelled left . '
my_question = 'Sandra got the milk ?'
#Put the data in the same format as before
my_data = [(my_story.split(), my_question.split(),'yes')]

#Vectorize this data
my_story, my_ques, my_ans = vectorize_stories(my_data)

#Make the prediction
pred_results = model.predict(([my_story,my_ques]))

val_max = np.argmax(pred_results[0])

#Correct prediction!
for key,val in tokenizer.word_index.items():
    if val == val_max:
        k = key
print(k)

#Confidence
print("pred prob:",pred_results[0][val_max])
