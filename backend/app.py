from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import os

app = Flask(__name__)
CORS(app)  # This will allow our frontend to communicate with the backend

# Simple in-memory storage for chat history
chat_history = []

# Basic AI response function (to be expanded)
def generate_ai_response(user_message):
    # This is where you would integrate a real AI model
    # For now, we'll just return a simple response
    responses = [
        "That's interesting. Tell me more!",
        "I understand what you're saying.",
        "How does that make you feel?",
        "What else would you like to discuss?",
        "I'm here to help with any questions you have."
    ]
    
    # Simple keyword-based responses (80% implementation)
    user_message = user_message.lower()
    if "hello" in user_message or "hi" in user_message:
        return "Hello there! How can I assist you today?"
    elif "how are you" in user_message:
        return "I'm just a program, but I'm functioning as expected! How can I help you?"
    elif "bye" in user_message or "goodbye" in user_message:
        return "Goodbye! Feel free to come back anytime."
    elif "help" in user_message:
        return "I'm here to chat with you. You can ask me anything!"
    elif "name" in user_message:
        return "I'm your AI assistant. You can call me whatever you like!"
    else:
        # Return a random response from our list
        import random
        return random.choice(responses)

@app.route('/')
def home():
    return jsonify({"message": "AI Chat Agent Backend is Running"})

@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        user_message = data.get('message', '')
        
        if not user_message:
            return jsonify({"error": "No message provided"}), 400
        
        # Generate AI response
        ai_response = generate_ai_response(user_message)
        
        # Store in chat history
        chat_entry = {
            "user": user_message,
            "ai": ai_response
        }
        chat_history.append(chat_entry)
        
        return jsonify({
            "user_message": user_message,
            "ai_response": ai_response,
            "chat_history": chat_history
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/history', methods=['GET'])
def get_history():
    return jsonify({"chat_history": chat_history})

@app.route('/clear', methods=['POST'])
def clear_history():
    global chat_history
    chat_history = []
    return jsonify({"message": "Chat history cleared"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5003, debug=True)