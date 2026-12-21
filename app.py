from flask import Flask, request
import requests
import os
app = Flask(__name__)
ACCESS_TOKEN = "TUMCHA_ACCESS_TOKEN"
PHONE_NUMBER_ID = "TUMCHA_PHONE_NUMBER_ID"
VERIFY_TOKEN = "chhatrapati123"

def send_message(to, text):
    url = f"https://graph.facebook.com/v18.0/{PHONE_NUMBER_ID}/messages"
    headers = {"Authorization": f"Bearer {ACCESS_TOKEN}", "Content-Type": "application/json"}
    data = {"messaging_product": "whatsapp", "to": to, "type": "text", "text": {"body": text}}
    requests.post(url, headers=headers, json=data)

WELCOME_MSG = """नमस्कार 🙏
*छत्रपती ऍग्रो सोल्युशन्स अँड सप्लाय* मध्ये आपले स्वागत आहे!
करंदवाडी, आष्टा, सांगली
शेतीसाठी लागणारे सर्व साहित्य एकाच ठिकाणी मिळेल.
कृपया एक पर्याय निवडा:
1. बियाणे व रोपे
2. खते व औषधे
3. शेती उपकरणे
4. जनावरांचे खाद्य व औषधे
5. माती व पाणी परीक्षण
6. तज्ञांचा सल्ला / डॉक्टर कन्सल्टेशन
7. पत्ता व वेळ
8. माणसाशी बोलायचे आहे"""

REPLIES = {
"1": "बियाणे व रोपे: आमच्याकडे सीड्स, हायब्रीड बियाणे, भाजीपाला रोपे, फळझाडांची रोपे उपलब्ध आहेत. तुम्हाला कोणत्या पिकासाठी हवे आहे? पीकाचे नाव लिहून पाठवा.",
"2": "खते व औषधे: सर्व नामांकित कंपन्यांची खते, कीटकनाशके, बुरशीनाशके उपलब्ध आहेत. कोणत्या पिकावर कोणता रोग आहे ते लिहा किंवा फोटो पाठवा.",
"3": "शेती उपकरणे: फवारणी पंप, ठिबक साहित्य, अवजारे, स्प्रेअर उपलब्ध आहेत. तुम्हाला कोणते उपकरण हवे आहे ते लिहा.",
"4": "जनावरांचे खाद्य व औषधे: गाय, म्हैस, शेळी, कोंबड्या यांच्यासाठी खाद्य, कॅल्शियम, औषधे उपलब्ध आहेत. कोणत्या जनावरासाठी हवे आहे ते लिहा.",
"5": "माती व पाणी परीक्षण: माती व पाणी परीक्षण करून अहवालानुसार खतांचे योग्य नियोजन करून दिले जाते. नमुना कसा आणायचा यासाठी 'नमुना' असे लिहा.",
"6": "तज्ञांचा सल्ला: शेतीविषयक सल्ला व जनावरांसाठी डॉक्टर कन्सल्टेशन उपलब्ध आहे. कृपया असे लिहा: नाव, गाव, समस्या. आम्ही लवकरच संपर्क करू.",
"7": "पत्ता: छत्रपती ऍग्रो सोल्युशन्स अँड सप्लाय, करंदवाडी, आष्टा, ता. वाळवा, जि. सांगली. वेळ: सकाळी ८ ते रात्री ८. संपर्क: 9834187172",
"8": "धन्यवाद! तुमचा मेसेज मिळाला आहे. थोड्याच वेळात आमचा माणूस तुमच्याशी बोलेल. घाई असल्यास 9834187172 वर कॉल करा.",
"नमुना": "माती परीक्षणासाठी १ फूट खोलातून ४-५ ठिकाणची माती घेऊन एकत्र करून ५०० ग्रॅम माती पिशवीत घेऊन दुकानात आणा."
}

@app.route("/webhook", methods=["GET"])
def verify():
    if request.args.get("hub.verify_token") == VERIFY_TOKEN:
        return request.args.get("hub.challenge")
    return "Token चुकीचा आहे", 403

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json()
    try:
        msg = data['entry'][0]['changes'][0]['value']['messages'][0]
        from_num = msg['from']
        user_text = msg['text']['body'].strip().lower()
        if user_text in ["hi", "hello", "hey", "नमस्कार", "हाय"]:
            send_message(from_num, WELCOME_MSG)
        elif user_text in REPLIES:
            send_message(from_num, REPLIES[user_text])
        elif "किंमत" in user_text or "दर" in user_text or "भाव" in user_text:
            send_message(from_num, "कोणत्या वस्तूची किंमत हवी आहे ते लिहा, आजचा दर सांगतो.")
        elif "डिलिव्हरी" in user_text:
            send_message(from_num, "होय, आष्टा परिसरात डिलिव्हरी उपलब्ध आहे. तुमचे गाव कोणते?")
        else:
            send_message(from_num, "तुमचा मेसेज मिळाला आहे. कृपया मेनू मधून १ ते ८ पैकी एक नंबर निवडा. मेनू पुन्हा पाहण्यासाठी 'Hi' लिहा.")
    except Exception as e:
        print(e)
    return "OK", 200

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
