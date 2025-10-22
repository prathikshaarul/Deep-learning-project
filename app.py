from flask import Flask, render_template, request, jsonify
import re
import random

app = Flask(__name__)

# Knowledge base for deep learning and neural networks
patterns = {
    r'hi|hello|hey': [
        "Hello! I can answer questions about deep learning and neural networks.",
        "Hi there! Ask me anything about neural networks."
    ],
    r'what is deep learning|define deep learning': [
        "Deep learning is a subset of machine learning that uses neural networks with many layers to learn from data.",
        "It is a technique where models learn hierarchical representations of data automatically."
    ],
    r'what is a neural network|define neural network': [
        "A neural network is a computational model inspired by the human brain, consisting of layers of interconnected nodes called neurons.",
        "It is used to recognize patterns and solve complex tasks by learning from data."
    ],
    r'types of neural networks': [
        "Some types of neural networks are: Feedforward NN, CNN, RNN, GANs.",
        "There are many types, including CNNs for images and RNNs for sequences like text or speech."
    ],
    r'what is cnn|convolutional neural network': [
        "A CNN is a type of neural network mainly used for image recognition and processing. It uses convolutional layers to extract features from images."
    ],
    r'what is rnn|recurrent neural network': [
        "An RNN is designed for sequence data like text or time series. It has loops that allow information to persist across steps."
    ],
    r'train|training a neural network': [
        "Training a neural network involves feeding data into the model, calculating loss, and updating weights using backpropagation and optimizers like Adam or SGD."
    ],
    r'activation function': [
        "Activation functions decide whether a neuron should be activated or not. Examples: ReLU, Sigmoid, Tanh, Softmax."
    ],
    r'optimizer': [
        "Optimizers are algorithms used to minimize the loss function during training. Examples: SGD, Adam, RMSprop."
    ],
    r'loss function': [
        "A loss function measures how well the neural network is performing. Examples: MSE for regression, Cross-Entropy for classification."
    ],
    r'bye|goodbye|see you': [
        "Goodbye! Keep learning about deep learning!", 
        "See you! Stay curious about neural networks."
    ],
    r'.*': [
        "Sorry, I can only answer questions about deep learning and neural networks.",
        "Hmm, I didn't understand. Ask me about neural networks, CNN, RNN, training, or deep learning."
    ]
}

# Function to get chatbot response
def get_response(user_input):
    user_input = user_input.lower()
    for pattern, responses in patterns.items():
        if re.search(pattern, user_input):
            return random.choice(responses)
    return random.choice(patterns[r'.*'])

# Routes
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    user_input = request.json.get("message")
    response = get_response(user_input)
    return jsonify({"response": response})

# Run app
if __name__ == "__main__":
    app.run(debug=True)
