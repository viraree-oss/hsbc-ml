import h5py
#Open the H5 file in read mode

with h5py.File('h5-neural-mod.h5', 'r') as file:
    print("Keys: ", file.keys())
    a_group_key = list(file.keys())[0]
 # Getting the data
    data = list(file[a_group_key])
    print(data)
