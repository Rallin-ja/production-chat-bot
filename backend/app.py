from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import pandas as pd
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__, static_folder="static")
CORS(app)   # allow all origins for testing

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, os.getenv('DATA_DIR', 'data'))
os.makedirs(DATA_DIR, exist_ok=True)

CHAT_XLSX = os.path.join(DATA_DIR, 'customer_interactions.xlsx')
PROD_XLSX = os.path.join(DATA_DIR, 'production_tasks.xlsx')

# ------------------------ Excel Helpers ------------------------
def append_row_xlsx(path, row_dict, sheet_name='Sheet1'):
    row_df = pd.DataFrame([row_dict])
    if os.path.exists(path):
        try:
            existing = pd.read_excel(path, sheet_name=sheet_name)
            merged = pd.concat([existing, row_df], ignore_index=True)
        except Exception as e:
            print(f"Error reading Excel file {path}: {e}")
            merged = row_df
    else:
        merged = row_df
    try:
        with pd.ExcelWriter(path, engine='openpyxl', mode='w') as writer:
            merged.to_excel(writer, index=False, sheet_name=sheet_name)
    except Exception as e:
        print(f"Error writing Excel file {path}: {e}")

# ------------------------ Simple Rule-based AI ------------------------
def classify_intent(text: str) -> str:
    t = text.lower()
    if any(k in t for k in ['hi', 'hello', 'hey']):
        return 'greeting'
    if 'price' in t or 'cost' in t or 'rate' in t:
        return 'price_query'
    if 'size' in t or 'sizes' in t:
        return 'size_query'
    if 'color' in t or 'colour' in t:
        return 'color_query'
    if 'order status' in t or ('status' in t and 'order' in t):
        return 'order_status'
    if 'place order' in t or 'new order' in t or 'order' in t:
        return 'new_order'
    return 'fallback'

def generate_reply(intent: str, text: str) -> str:
    if intent == 'greeting':
        return 'Hello! How can I help you with garments today?'
    if intent == 'price_query':
        return 'Our sample price list: Basic tee ₹180–₹240, Polo ₹280–₹360 (bulk dependent). Share quantity & fabric to get a quote.'
    if intent == 'size_query':
        return 'We support sizes XS–XXL by default, with custom grading available for bulk orders.'
    if intent == 'color_query':
        return 'Common colors in stock: black, white, navy, maroon, heather grey. Custom dyeing possible for MOQs.'
    if intent == 'order_status':
        return 'Please share your Order ID (e.g., ORD-1024) and I will check the latest status.'
    if intent == 'new_order':
        return 'To place an order, share: style, quantity, color, size breakdown, and due date. I will log it for the team.'
    return "I'm not sure I understood. You can ask about price, sizes, colors, order status, or place a new order."

# ------------------------ API Routes ------------------------
@app.route('/api/chat', methods=['POST'])
def api_chat():
    try:
        data = request.get_json(force=True)
        message = str(data.get('message', '')).strip()
        user_id = str(data.get('user_id', 'anonymous'))

        if not message:
            return jsonify({'ok': False, 'error': 'Message cannot be empty'}), 400

        ts = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        intent = classify_intent(message)
        reply = generate_reply(intent, message)

        log_row = {
            'timestamp': ts,
            'user_id': user_id,
            'message': message,
            'intent': intent,
            'reply': reply
        }
        append_row_xlsx(CHAT_XLSX, log_row, sheet_name='chats')

        return jsonify({'ok': True, 'intent': intent, 'reply': reply})
    except Exception as e:
        print(f"Error in /api/chat: {e}")
        return jsonify({'ok': False, 'error': 'Internal server error'}), 500

@app.route('/api/production', methods=['POST'])
def api_production():
    try:
        data = request.get_json(force=True)
        ts = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

        required_fields = ['order_id', 'style', 'quantity', 'due_date', 'status']
        for field in required_fields:
            if not data.get(field):
                return jsonify({'ok': False, 'error': f'Missing field: {field}'}), 400

        row = {
            'timestamp': ts,
            'order_id': data.get('order_id'),
            'style': data.get('style'),
            'quantity': data.get('quantity'),
            'due_date': data.get('due_date'),
            'status': data.get('status')
        }
        append_row_xlsx(PROD_XLSX, row, sheet_name='tasks')
        return jsonify({'ok': True})
    except Exception as e:
        print(f"Error in /api/production: {e}")
        return jsonify({'ok': False, 'error': 'Internal server error'}), 500

# ------------------------ Serve Frontend ------------------------
@app.route('/')
def root():
    return send_from_directory('static', 'index.html')

if __name__ == '__main__':
    host = os.getenv('BACKEND_HOST', '127.0.0.1')
    port = int(os.getenv('BACKEND_PORT', 5000))
    debug = os.getenv('DEBUG', 'True').lower() == 'true'
    app.run(host=host, port=port, debug=debug)
