import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib
import re

data = {
    'url': [
        'http://example.com', 'https://secure-site.com', 'http://192.168.0.1',
        'http://login.yourbank.com', 'https://phishing-site.biz/login'
    ],
    'label': [0, 0, 1, 1, 1]
}

df = pd.DataFrame(data)

def extract_features(url):
    return {
        'url_length': len(url),
        'has_https': int(url.startswith('https')),
        'has_ip': int(re.match(r'^http[s]?://(\d{1,3}\.){3}\d{1,3}', url) is not None),
        'count_dots': url.count('.'),
        'has_at': int('@' in url),
        'has_dash': int('-' in url),
    }

features = df['url'].apply(extract_features).apply(pd.Series)
X = features
y = df['label']

model = RandomForestClassifier()
model.fit(X, y)

joblib.dump(model, 'url_model.pkl')
print("✅ Model saved as url_model.pkl")
