from flask import Flask, render_template, request
from src.chat.helper import ChatBot

app = Flask(__name__)

print('Init ChatBot')
chatbot = ChatBot()
chatbot._initilize_chat_bot()
print('Successfully created')

def qa(query_dict):
    """Wrapper function to match the expected interface"""
    query = query_dict["query"]
    result = chatbot.generate_res(query)
    return {"result": result}

@app.route("/")
def index():
    return render_template('chat.html')

@app.route("/get", methods=["GET", "POST"])
def chat():
    msg = request.form["msg"]
    print("User Query:", msg)
    result = qa({"query": msg})
    print("Response:", result["result"])
    return str(result["result"])

if __name__ == "__main__":
    app.run(debug=True)

