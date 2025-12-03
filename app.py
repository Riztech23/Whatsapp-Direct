from flask import Flask, render_template, request, redirect
from urllib.parse import quote

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    phone = request.form.get('phone', '')
    message = request.form.get('message', '')
    
    # Format nomor
    phone = phone.replace(' ', '').replace('-', '')
    
    # Jika diawali 0, ganti dengan 62
    if phone.startswith('0'):
        phone = '62' + phone[1:]
    elif not phone.startswith('62'):
        phone = '62' + phone
    
    # Buat URL WhatsApp
    wa_url = f"https://wa.me/{phone}"
    if message:
        wa_url += f"?text={quote(message)}"
    
    return redirect(wa_url)

if __name__ == '__main__':
    app.run(debug=True)