from pylab import *
from keras.models import Sequential
from keras.layers import Dense
import matplotlib.pyplot as plt



# Generate dummy data
data = data = linspace(1,2,100).reshape(-1,1)
y = data*5


# Define the model
def baseline_model():
    global num_neurons
    model = Sequential()
    model.add(Dense(num_neurons, activation = 'linear', input_dim = 1))
    model.add(Dense(1 , activation = 'linear'))
    model.compile(optimizer = 'rmsprop', loss = 'mean_squared_error')
    return model

# set num_neurons in first dense layer (You may change it later)
num_neurons = 17

# Use the model
regr = baseline_model()
regr.fit(data,y,epochs =200, verbose = 0)
regr.save("h5-neural-mod.h5")

plt.plot(data, regr.predict(data), 'bo', data,y, 'k-')
plt.savefig('mysite/static/h5-neural.jpg')
