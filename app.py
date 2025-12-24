from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/detect', methods=['POST'])
def detect_phishing():
    data = request.get_json()
    link = data.get('link')

    # In a real application, you would implement your phishing detection logic here.
    # This is a very basic example.
    
    # 1. Check for common phishing keywords (very basic)
    phishing_keywords = ["login", "verify", "update", "security", "paypal", "bank", "account"]
    if any(keyword in link.lower() for keyword in phishing_keywords):
        is_phishing = True
        return jsonify({'is_phishing': is_phishing})

    # 2. Check for suspicious TLDs or common URL shorteners that can hide malicious links
    suspicious_tlds = [".zip", ".xyz", ".top", ".site", ".info"]
    if any(tld in link.lower() for tld in suspicious_tlds):
        is_phishing = True
        return jsonify({'is_phishing': is_phishing})

    shorteners = ["bit.ly", "tinyurl.com", "goo.gl", "ow.ly"]
    if any(shortener in link.lower() for shortener in shorteners):
        is_phishing = True
        return jsonify({'is_phishing': is_phishing})

    # 3. Check for non-HTTPS links (phishing sites often use HTTP)
    if not link.lower().startswith("https://"):
        is_phishing = True
        return jsonify({'is_phishing': is_phishing})

    # 4. Basic IP address in domain check
    ip_pattern = re.compile(r'\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b')
    if ip_pattern.search(link.split('/')[2] if len(link.split('/')) > 2 else link):
        is_phishing = True
        return jsonify({'is_phishing': is_phishing})


    is_phishing = False

    return jsonify({'is_phishing': is_phishing})

if __name__ == '__main__':
    app.run(debug=True)
