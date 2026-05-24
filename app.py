from flask import Flask, render_template, request, jsonify
from datetime import datetime
import os
import re

app = Flask(__name__)

LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "chat.txt")

os.makedirs(LOG_DIR, exist_ok=True)


def extract_name(user_text):
    text = user_text.lower()

    patterns = [
        r"naa peru ([a-zA-Z\u0900-\u097F\u0C00-\u0C7F]+)",
        r"na peru ([a-zA-Z\u0900-\u097F\u0C00-\u0C7F]+)",
        r"naa per ([a-zA-Z\u0900-\u097F\u0C00-\u0C7F]+)",
        r"na per ([a-zA-Z\u0900-\u097F\u0C00-\u0C7F]+)",
        r"mera naam ([a-zA-Z\u0900-\u097F\u0C00-\u0C7F]+)",
        r"my name is ([a-zA-Z\u0900-\u097F\u0C00-\u0C7F]+)",

        # Hindi speech recognition possible outputs
        r"मेरा नाम ([a-zA-Z\u0900-\u097F\u0C00-\u0C7F]+)",
        r"नाम ([a-zA-Z\u0900-\u097F\u0C00-\u0C7F]+)",
        r"ना पेरे ([a-zA-Z\u0900-\u097F\u0C00-\u0C7F]+)",
        r"नापेरे ([a-zA-Z\u0900-\u097F\u0C00-\u0C7F]+)",
        r"पेरे ([a-zA-Z\u0900-\u097F\u0C00-\u0C7F]+)",

        # Telugu speech recognition possible outputs
        r"నా పేరు ([a-zA-Z\u0900-\u097F\u0C00-\u0C7F]+)",
        r"పేరు ([a-zA-Z\u0900-\u097F\u0C00-\u0C7F]+)"
    ]

    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            return match.group(1).capitalize()

    return None


def get_bot_reply(user_text):
    text = user_text.lower()
    name = extract_name(user_text)

    if name:
        return f"Namaste {name} ji, aapko kaise help chahiye?"

    # Greeting
    if any(word in text for word in [
        "namaste", "hello", "hi", "hai", "helo",
        "నమస్తే", "హాయ్", "హలో",
        "नमस्ते", "हाय", "हेलो"
    ]):
        return "Namaste ji, meeku ela help cheyali?"

    # Demo
    if any(word in text for word in [
        "demo", "software demo", "demo kavali", "demo chahiye",
        "డెమో", "సాఫ్ట్వేర్", "सॉफ्टवेयर", "डेमो", "सॉफ्टवेयर डेमो"
    ]):
        return "Sure, meeku software demo schedule chestanu."

    # Services
    if any(word in text for word in [
        "services", "service", "emi services", "what services",
        "సర్వీసెస్", "సేవలు", "सेवा", "सर्विस"
    ]):
        return "Maa services: website development, app development, software demo, and chatbot solutions."

    # Price
    if any(word in text for word in [
        "price", "cost", "rate", "dhara", "amount", "entha",
        "ధర", "రేట్", "ఎంత", "कितना", "प्राइस", "कॉस्ट", "रेट"
    ]):
        return "Pricing project requirement batti depend avtundi. Mee details share chesthe maa team price cheptundi."

    # Contact
    if any(word in text for word in [
        "contact", "phone", "number", "call", "mobile",
        "కాంటాక్ట్", "ఫోన్", "నెంబర్", "సంప్రదించండి",
        "संपर्क", "फोन", "नंबर", "कॉल"
    ]):
        return "Mee contact number share cheyyandi. Maa team meeku call chestundi."

    # Location
    if any(word in text for word in [
        "location", "office", "address", "ekkada", "where",
        "లొకేషన్", "ఆఫీస్", "అడ్రస్", "ఎక్కడ",
        "कहाँ", "पता", "ऑफिस", "लोकेशन"
    ]):
        return "Maa team online support provide chestundi. Office details kosam maa team contact chestundi."

    # Timings
    if any(word in text for word in [
        "timing", "timings", "time", "working hours", "open", "close",
        "టైమ్", "సమయం", "వర్కింగ్ టైమ్",
        "कब", "समय", "टाइम", "खुला"
    ]):
        return "Maa support timings Monday to Saturday, 10 AM to 6 PM."

    # Help
    if any(word in text for word in [
        "help", "sahayam", "సహాయం", "madad",
        "హెల్ప్", "हेल्प", "मदद", "सहायता"
    ]):
        return "Cheppandi ji, demo, price, services, contact lo emi help kavali?"

    # Thank you
    if any(word in text for word in [
        "thank you", "thanks", "dhanyavad", "ధన్యవాదాలు",
        "ధన్యవాదం", "धन्यवाद", "थैंक यू"
    ]):
        return "Welcome ji, inka emaina help kavala?"

    # Bye
    if any(word in text for word in [
        "bye", "goodbye", "vellostha", "bye bye",
        "బై", "వెళ్తాను", "बाय", "अलविदा"
    ]):
        return "Bye ji, have a nice day!"

    return "Sorry ji, nenu clear ga ardham chesukoledu. Demo, price, services, contact lo emi kavalo cheppandi."


def save_chat(user_text, bot_reply):
    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(f"\nTime: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        file.write(f"User: {user_text}\n")
        file.write(f"Bot: {bot_reply}\n")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")

    bot_reply = get_bot_reply(user_message)
    save_chat(user_message, bot_reply)

    return jsonify({"reply": bot_reply})


if __name__ == "__main__":
    app.run(debug=True)