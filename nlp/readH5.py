import h5py
#Open the H5 file in read mode

with h5py.File('Z_chatbot_100_epochs.h5', 'r') as file:
    print("Keys: ", file.keys())
    a_group_key = list(file.keys())[0]
 # Getting the data
    data = list(file[a_group_key])
    print(data)
    print('----model_weights----')
    vectors=file['model_weights']
    print(vectors)
    for v in vectors:
        print(v)

    weights={}
    keys=[]
    file.visit(keys.append) # append all keys to list
    for key in keys:
        if ':' in key: # contains data if ':' in key
            print(file[key].name)
            weights[file[key].name] = file[key]
    print(weights)
