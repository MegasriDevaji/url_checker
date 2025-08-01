from flask import Flask, render_template, request
import joblib
import re

app = Flask(__name__)
model = joblib.load('url_model.pkl')

def extract_features(url):
    return [
        len(url),  # url_length
        int(url.startswith('https')),  # has_https
        int(re.match(r'^http[s]?://(\d{1,3}\.){3}\d{1,3}', url) is not None),  # has_ip
        url.count('.'),  # count_dots
        int('@' in url),  # has_at
        int('-' in url),  # has_dash
    ]

def explain_features(url):
    return {
        "URL Length": f"{len(url)} characters",
        "Uses HTTPS": "✅ Yes" if url.startswith('https') else "❌ No",
        "Contains IP Address": "❌ No" if not re.match(r'^http[s]?://(\d{1,3}\.){3}\d{1,3}', url) else "⚠️ Yes",
        "Dot Count": f"{url.count('.')} dots",
        "Has '@' Symbol": "⚠️ Yes" if '@' in url else "✅ No",
        "Has '-' Dash": "⚠️ Yes" if '-' in url else "✅ No",
    }

@app.route('/', methods=['GET', 'POST'])
def home():
    result = None
    explanation = {}
    confidence = None

    if request.method == 'POST':
        url = request.form['url']
        features = extract_features(url)
        explanation = explain_features(url)
        prediction_proba = model.predict_proba([features])[0]
        prediction = model.predict([features])[0]
        confidence = int(max(prediction_proba) * 100)

        result = "Illegal (Phishing/Malicious)" if prediction == 1 else "Legal (Safe)"

    return render_template('index.html', result=result, explanation=explanation, confidence=confidence)

if __name__ == '__main__':
    app.run(debug=True)
