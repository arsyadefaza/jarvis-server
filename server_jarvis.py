# File: server_jarvis.py
from flask import Flask, request, jsonify
import datetime

# Inisialisasi aplikasi Flask
app = Flask(__name__)

def process_command(command):
    """Fungsi ini berisi semua logika Jarvis untuk memproses perintah."""
    command = command.lower()
    response_text = ""

    print(f"Menerima perintah: '{command}'")

    if 'hello' in command:
        response_text = "Hello, Sir. How can I assist you?"
    elif 'what is your name' in command:
        response_text = "My name is Jarvis."
    elif 'what time is it' in command:
        time = datetime.datetime.now().strftime('%I:%M %p')
        response_text = f"The current time is {time}, Sir."
    elif 'goodbye' in command or 'exit' in command:
        response_text = "Goodbye, Sir."
    else:
        response_text = "I'm sorry Sir, I don't understand that command."
    
    print(f"Mengirim jawaban: '{response_text}'")
    return response_text

@app.route("/ask", methods=['POST'])
def ask_jarvis():
    """Endpoint API untuk menerima perintah dari Client."""
    data = request.get_json()
    
    if not data or 'command' not in data:
        return jsonify({"error": "Request tidak valid."}), 400
        
    command_text = data['command']
    response = process_command(command_text)
    
    return jsonify({"response": response})

if __name__ == '__main__':
    print("Server Jarvis sedang berjalan di http://0.0.0.0:5000")
    # 'host=0.0.0.0' membuat server bisa diakses dari perangkat lain di jaringan Anda
    app.run(host='0.0.0.0', port=5000)