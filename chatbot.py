from flask import Flask, request, jsonify
from transformers import GPT2LMHeadModel, GPT2Tokenizer


class ConversationalModel:
    """Class for handling the conversational model."""

    def __init__(self):
        # Load small, public GPT-2 and keep in eval mode (no gradients)
        self.model = GPT2LMHeadModel.from_pretrained("gpt2")
        self.tokenizer = GPT2Tokenizer.from_pretrained("gpt2")
        self.model.eval()

    def train(self, data):
        """
        Train the conversational model.

        Args:
            data (pd.DataFrame): Training data.

        Returns:
            Model: Trained model.
        """
        # Implement fine-tuning here if needed
        pass

    def generate_response(self, prompt: str) -> str:
        """
        Generate a response from the model.

        Args:
            prompt (str): User input prompt.

        Returns:
            str: Generated response from the model.
        """
        inputs = self.tokenizer.encode(prompt, return_tensors="pt")
        outputs = self.model.generate(inputs, max_length=50, num_return_sequences=1)
        response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
        return response


app = Flask(__name__)
model = ConversationalModel()


@app.get("/")
def index():
    # Simple health page to avoid 404 on GET /
    return "OK"


@app.route("/chat", methods=["POST"])
def chat():
    payload = request.get_json(silent=True) or {}
    user_input = payload.get("message", "")
    response = model.generate_response(user_input)
    return jsonify({"response": response})


if __name__ == "__main__":
    app.run(debug=True)

