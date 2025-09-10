from flask import Flask, render_template
from flask_socketio import SocketIO

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

@app.route('/')
def index():
    return render_template('index.html')

# Handle client connection
@socketio.on('connect')
def handle_connect():
    print("Client connected")

# Handle client disconnection
@socketio.on('disconnect')
def handle_disconnect():
    print("Client disconnected")

# Handle gesture events
@socketio.on('gesture')
def handle_gesture(data):
    print("Gesture received:", data)  # debug log
    # you can also broadcast to frontend:
    socketio.emit('gesture', data)

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=5000, debug=True)
