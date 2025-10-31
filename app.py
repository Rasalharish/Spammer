from flask import Flask, render_template, request, jsonify
from spam_detector.detector import SpamDetector
import os
import logging

# --- Logging Setup ---
# Create logs directory if it doesn't exist
if not os.path.exists('logs'):
    os.makedirs('logs')

# Configure logger for message history
logger = logging.getLogger('MessageHistoryLogger')
logger.setLevel(logging.INFO)
handler = logging.FileHandler('logs/message_history.log', encoding='utf-8')
formatter = logging.Formatter('%(asctime)s - %(message)s')
handler.setFormatter(formatter)
logger.addHandler(handler)
# --- End Logging Setup ---

app = Flask(__name__)

# Initialize the spam detector
detector = SpamDetector()

# Helper function to read recent messages from the log file
def get_recent_messages():
    log_file = 'logs/message_history.log'
    if os.path.exists(log_file):
        with open(log_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            # Extract the message part from each log line
            messages = [line.split(' - ', 1)[1].strip() for line in lines if ' - ' in line]
            return messages[-10:]  # Last 10 messages
    return []

# Home route
@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    message = ""
    deleted = False

    if request.method == 'POST':
        message = request.form['message']
        result = detector.predict(message)
        logger.info(message)  # Log the checked message

    recent_messages = get_recent_messages()

    return render_template(
        'index.html',
        result=result,
        message=message,
        deleted=deleted,
        recent_messages=recent_messages
    )

# Route for deletion
@app.route('/delete', methods=['POST'])
def delete_message():
    message = request.form['message']
    logger.info(message)  # Log the message to be "deleted" (added to history)

    recent_messages = get_recent_messages()

    return render_template(
        'index.html',
        result=None,
        message="",
        deleted=True,
        recent_messages=recent_messages
    )

@app.route('/api/message', methods=['POST'])
def api_message():
    data = request.get_json()
    user_msg = data.get('text', '')
    result = detector.predict(user_msg)
    logger.info(user_msg)  # Log the checked message

    return jsonify({
        "message": user_msg,
        "result": result
    })

@app.route('/api/delete', methods=['POST'])
def api_delete():
    data = request.get_json()
    msg_to_delete = data.get('text', '')
    logger.info(msg_to_delete)  # Log the message

    return jsonify({
        "message": msg_to_delete,
        "status": "Deleted"
    })

if __name__ == '__main__':
    app.run(debug=True)
