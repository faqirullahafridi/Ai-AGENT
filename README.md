# AI Chat Agent

This is an 80% completed AI chat agent with both backend and frontend components. The application allows users to chat with a simple AI assistant.

## Project Structure

```
ai_chat_agent/
├── backend/
│   ├── app.py          # Flask backend application
│   └── requirements.txt # Python dependencies
└── frontend/
    └── index.html      # Frontend HTML file
```

## Features Implemented (80% Complete)

1. **Backend (Python/Flask)**:
   - REST API endpoints for chat functionality
   - Basic AI response generation
   - Chat history storage
   - CORS support for frontend communication

2. **Frontend (HTML/CSS/JS)**:
   - Simplified ChatGPT-like interface
   - Responsive chat design
   - Message display for user and AI
   - Send messages via button or Enter key
   - Example prompts for quick start

## Setup Instructions

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment (optional but recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the backend server:
   ```bash
   python app.py
   ```
   
   The backend will be available at `http://localhost:5003`

### Frontend Setup

1. Open `frontend/index.html` in a web browser

2. The frontend will communicate with the backend at `http://localhost:5003`

## API Endpoints

- `GET /` - Health check endpoint
- `POST /chat` - Send a message to the AI
- `GET /history` - Retrieve chat history
- `POST /clear` - Clear chat history

## What Needs to Be Added (20% Remaining Work)

1. **Advanced AI Integration**:
   - Integrate with a real AI model (OpenAI GPT, Hugging Face models, etc.)
   - Add context awareness to maintain conversation state
   - Implement sentiment analysis for better responses

2. **Backend Improvements**:
   - Persistent storage (database) for chat history instead of in-memory storage
   - User authentication and session management
   - Rate limiting to prevent abuse
   - Error handling and logging improvements

3. **Frontend Enhancements**:
   - User authentication interface
   - Multiple chat sessions
   - Typing indicators for AI responses
   - Message timestamps
   - File/image upload capability
   - Dark/light mode toggle

4. **Deployment**:
   - Docker configuration for containerization
   - Production deployment scripts
   - Environment variable configuration
   - SSL/HTTPS setup

5. **Additional Features**:
   - Voice input/output capabilities
   - Multi-language support
   - Chatbot personality customization
   - Integration with external APIs (weather, news, etc.)

## Example Usage

1. Start the backend server
2. Open the frontend HTML file in a browser
3. Type a message in the input field and press Send or Enter
4. Receive a response from the AI assistant
5. Continue the conversation

## Contributing

To extend this 80% completed application:
1. Fork the repository
2. Create a feature branch
3. Implement additional features
4. Submit a pull request

## License

This project is for educational purposes and can be freely modified and extended.