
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