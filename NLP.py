import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Embedding

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.utils import to_categorical


eng_texts = ["hello", "how are you", "good morning", "thank you"]
uz_texts = ["salom", "qalaysiz", "xayrli tong", "rahmat"]


tokenizer_eng = Tokenizer()
tokenizer_eng.fit_on_texts(eng_texts)
seq_eng = tokenizer_eng.texts_to_sequences(eng_texts)
seq_eng = pad_sequences(seq_eng, padding='post')

tokenizer_uz = Tokenizer()
tokenizer_uz.fit_on_texts(uz_texts)
seq_uz = tokenizer_uz.texts_to_sequences(uz_texts)
seq_uz = pad_sequences(seq_uz, padding='post')


vocab_eng = len(tokenizer_eng.word_index) + 1
vocab_uz = len(tokenizer_uz.word_index) + 1
max_len_eng = seq_eng.shape[1]
max_len_uz = seq_uz.shape[1]


y = to_categorical(seq_uz, num_classes=vocab_uz)

model = Sequential()
model.add(Embedding(input_dim=vocab_eng, output_dim=64))
model.add(LSTM(128))
model.add(Dense(max_len_uz * vocab_uz, activation='softmax'))

model.compile(optimizer='adam', loss='categorical_crossentropy')

X = seq_eng
y = y.reshape(len(y), max_len_uz * vocab_uz)
model.fit(X, y, epochs=50, verbose=1)

def translate_nn(text):
    seq = tokenizer_eng.texts_to_sequences([text])
    seq = pad_sequences(seq, maxlen=max_len_eng, padding='post')
    pred = model.predict(seq)
    pred = pred.reshape(max_len_uz, vocab_uz)
    idxs = np.argmax(pred, axis=1)
    words = []
    for idx in idxs:
        for word, i in tokenizer_uz.word_index.items():
            if i == idx:
                words.append(word)
    return " ".join(words)

print("Mini Neural Translator Demo")
print("hello ->", translate_nn("hello"))
print("how are you ->", translate_nn("how are you"))
