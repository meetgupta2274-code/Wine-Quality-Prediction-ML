import numpy as np
import pickle

# Load model
model = pickle.load(open("models/model.pkl", "rb"))

# Example input
input_data = (7.5,0.5,0.36,6.1,0.071,17.0,102.0,0.9978,3.35,0.8,10.5)

input_array = np.asarray(input_data).reshape(1, -1)

prediction = model.predict(input_array)

if prediction[0] == 1:
    print("Good Quality Wine")
else:
    print("Bad Quality Wine")