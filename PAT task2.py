import re
import requests

def is_suspicious_url(url):
    suspicious_patterns = [
        r"https?://.*-secure.*\..*",
        r"https?://.*\.xyz",
        r"https?://.*\.tk",
        r"https?://.*\.click",
        r"https?://.*login.*\..*"
    ]
    
    for pattern in suspicious_patterns:
        if re.match(pattern, url):
            return True, "Matches phishing-like pattern"
    
    return False, "Looks clean"

def check_with_google_safe_browsing(url):
    api_key = "YOUR_API_KEY"
    endpoint = "https://safebrowsing.googleapis.com/v4/threatMatches:find?key=" + api_key
    payload = {
        "client": {
            "clientId": "your-app",
            "clientVersion": "1.0"
        },
        "threatInfo": {
            "threatTypes": ["MALWARE", "SOCIAL_ENGINEERING"],
            "platformTypes": ["ANY_PLATFORM"],
            "threatEntryTypes": ["URL"],
            "threatEntries": [{"url": url}]
        }
    }
    response = requests.post(endpoint, json=payload)
    return "Malicious" if response.json().get("matches") else "Safe"

# Example use
url = input("Enter URL to check: ")
flag, reason = is_suspicious_url(url)
print(f"🚨 Suspicion Check: {reason}")
# Uncomment below to check with Google Safe Browsing
# print(f"🛡️ API Reputation Check: {check_with_google_safe_browsing(url)}")
