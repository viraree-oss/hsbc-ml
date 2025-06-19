import pickle
import numpy as np

train_data=[]
test_data=[]

#retrieve training data
with open('train_qa.txt', 'rb') as f:
    train_data = pickle.load(f)

#retrieve test data
with open('test_qa.txt', 'rb') as f:
    test_data = pickle.load(f)

if __name__=='__main__':    
    print(train_data[10])
    print (' '.join(train_data[10][0]))
    print (' '.join(train_data[10][1]))
    print (' '.join(train_data[10][2]))
