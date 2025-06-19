from buildVocab import *
from prepData import *
from keras.preprocessing.sequence import pad_sequences
from keras.preprocessing.text import Tokenizer

#Create an instance of the tokenizer object:
tokenizer = Tokenizer(filters = [])
tokenizer.fit_on_texts(vocab)

#Tokenize the stories, questions and answers:
train_story_text = []
train_question_text = []
train_answers = []

#Separating each of the elements
for story,question,answer in train_data:
    train_story_text.append(story)
    train_question_text.append(question) 
    train_answers.append(answer)

#Coverting the text into the indexes 
train_story_seq = tokenizer.texts_to_sequences(train_story_text)



#Create a function for vectorizing the stories, questions and answers:
def vectorize_stories(data,word_index = tokenizer.word_index, max_story_len = max_story_len, max_question_len = max_question_len):
    #vectorized stories:
    X = []
    #vectorized questions:
    Xq = []
    #vectorized answers:
    Y = []
    
    for story, question, answer in data:
        #Getting indexes for each word in the story
        x = [word_index[word.lower()] for word in story]
        #Getting indexes for each word in the story
        xq = [word_index[word.lower()] for word in question]
        #For the answers
        y = np.zeros(len(word_index) + 1) #Index 0 Reserved when padding the sequences
        y[word_index[answer]] = 1
        
        X.append(x)
        Xq.append(xq)
        Y.append(y)
        
    #Now we have to pad these sequences:
    return(pad_sequences(X,maxlen=max_story_len), pad_sequences(Xq, maxlen=max_question_len), np.array(Y))
        

inputs_train, questions_train, answers_train = vectorize_stories(train_data)
inputs_test, questions_test, answers_test = vectorize_stories(test_data)

if __name__=='__main__':
    #Dictionary that maps every word in our vocab to an index
    # It has been automatically lowercased
    #This tokenizer can give different indexes for different words depending on when we run it
    print('tokenizer.word_index:',tokenizer.word_index)

    print('inputs_train[0]:',inputs_train[0])
    print('train_story_text[0]:',train_story_text[0])