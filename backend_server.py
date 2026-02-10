"""
Simple Flask Backend for Government Scheme Chatbot

This server receives messages from the frontend and returns bot responses.
It integrates with the chatbot logic from complete_demo.py
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import sys
import io

# Import chatbot components
from complete_demo import chatbot_flow

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend communication

# Store session states (in production, use Redis or database)
sessions = {}

@app.route('/chat', methods=['POST'])
def chat():
    """
    Handle chat messages from frontend
    
    Expected request body:
    {
        "message": "user message text"
    }
    
    Returns:
    {
        "reply": "bot response text"
    }
    """
    try:
        # Get message from request
        data = request.json
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({
                'reply': 'Please enter a message.'
            }), 400
        
        # Get or create session (using a default session for now)
        # In production, use session IDs from cookies or tokens
        session_id = 'default'
        session_state = sessions.get(session_id)
        
        # Process message through chatbot
        result = chatbot_flow(user_message, session_state)
        
        # Update session state
        sessions[session_id] = result['state']
        
        # Return response
        return jsonify({
            'reply': result['response'],
            'complete': result.get('complete', False),
            'schemes_found': result.get('schemes_found', 0)
        })
        
    except Exception as e:
        print(f"Error processing request: {e}")
        return jsonify({
            'reply': 'Sorry, I encountered an error processing your request. Please try again.'
        }), 500


@app.route('/reset', methods=['POST'])
def reset():
    """Reset the conversation session"""
    session_id = 'default'
    if session_id in sessions:
        del sessions[session_id]
    
    return jsonify({
        'reply': 'Conversation reset. Let\'s start fresh! Please share your age, occupation, state, and annual income.'
    })


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'message': 'Government Scheme Chatbot API is running'
    })


if __name__ == '__main__':
    # Set UTF-8 encoding for Windows
    if sys.platform == 'win32':
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    
    print("=" * 60)
    print("Government Scheme Chatbot - Backend Server")
    print("=" * 60)
    print("\nServer starting on http://localhost:8000")
    print("\nEndpoints:")
    print("  POST /chat   - Send chat messages")
    print("  POST /reset  - Reset conversation")
    print("  GET  /health - Health check")
    print("\nPress Ctrl+C to stop the server")
    print("=" * 60)
    print()
    
    app.run(host='0.0.0.0', port=8000, debug=True)
