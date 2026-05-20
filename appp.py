import os
from flask import Flask, request, jsonify, render_template_string
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

police_dashboard_db = []

@app.route('/api/scan', methods=['POST'])
def smart_user_scan():
    user_input = request.json.get('input_data', '').lower()
    user_ip = request.remote_addr
    state = request.json.get('state', 'Rajasthan')
    language = request.json.get('language', 'Hindi')
    
    result = {"status": "SAFE", "message": "Surakshit Link / Message."}
    
    if user_input.endswith('.apk') or 'malware' in user_input or 'keypad' in user_input:
        result = {"status": "DANGEROUS", "message": "🚨 DANGEROUS MALWARE DETECTED!"}
    elif any(keyword in user_input for keyword in ['lottery', 'kyc', 'free', 'win', 'bank', 'bna']):
        result = {"status": "SUSPICIOUS", "message": "⚠️ PHISHING ATTEMPT DETECTED!"}

    if result["status"] in ["DANGEROUS", "SUSPICIOUS"]:
        incident = {
            "case_id": f"VAASTAV-2026-{len(police_dashboard_db)+1:03d}",
            "threat": user_input,
            "level": result["status"],
            "ip": user_ip,
            "state": state,
            "language": language,
            "timestamp": "Real-Time Tracking Active"
        }
        police_dashboard_db.append(incident)
    return jsonify(result)

@app.route('/api/police_dashboard')
def professional_dashboard():
    html_template = """
    <html>
    <head>
        <title>Cyber Crime HQ - VAASTAV</title>
        <style>
            body { font-family: 'Segoe UI', sans-serif; background: #0a0e14; color: #ecf0f1; padding: 20px; }
            .header { background: #1c2833; padding: 20px; border-left: 10px solid #e74c3c; margin-bottom: 30px; }
            .stat-box { display: inline-block; background: #2c3e50; padding: 20px; border-radius: 10px; margin-right: 20px; min-width: 200px; }
            table { width: 100%; border-collapse: collapse; margin-top: 20px; background: #1a252f; }
            th, td { padding: 15px; border-bottom: 1px solid #34495e; text-align: left; }
            th { background: #e74c3c; color: white; }
            .badge-red { background: #c0392b; color: white; padding: 5px 10px; border-radius: 5px; font-weight: bold; }
            .badge-orange { background: #d35400; color: white; padding: 5px 10px; border-radius: 5px; font-weight: bold; }
            .map-container { background: #1c2833; padding: 15px; border-radius: 10px; margin-top: 20px; border: 1px solid #34495e;}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>🛡️ Project VAASTAV: National Cyber Crime Intelligence Feed</h1>
            <p>Police Headquarters - Digital Forensic Module (Pan-India Deployment Live)</p>
        </div>
        <div class="stat-box"><h3>Active Threats Detained</h3><h1 style="color:#e74c3c">{{ count }}</h1></div>
        <div class="stat-box"><h3>System Gateway</h3><h1 style="color:#2ecc71">ONLINE</h1></div>
        <div class="stat-box"><h3>Supported States</h3><h1 style="color:#3498db">ALL 28 STATES & UTs</h1></div>
        
        <div class="map-container">
            <h3>🗺️ Pan-India System Deployment Status:</h3>
            <p style="color: #2ecc71;"><b>● Active & Operational In:</b> Rajasthan, Maharashtra, Delhi, Uttar Pradesh, Gujarat, Punjab, Karnataka, Tamil Nadu, Andhra Pradesh, Telangana, Bihar, West Bengal, Kerala, and all other Indian States / UTs.</p>
        </div>

        <table>
            <tr><th>Case ID</th><th>Threat Content</th><th>Severity Level</th><th>State Origin</th><th>User Language</th><th>Source IP</th></tr>
            {% for case in cases %}
            <tr>
                <td><b>{{ case.case_id }}</b></td>
                <td style="color: #f1c40f;">{{ case.threat }}</td>
                <td><span class="{{ 'badge-red' if case.level == 'DANGEROUS' else 'badge-orange' }}">{{ case.level }}</span></td>
                <td><span style="color: #3498db; font-weight: bold;">📍 {{ case.state }}</span></td>
                <td>✍️ {{ case.language }}</td>
                <td>`{{ case.ip }}`</td>
            </tr>
            {% endfor %}
        </table>
    </body>
    </html>
    """
    return render_template_string(html_template, cases=police_dashboard_db[::-1], count=len(police_dashboard_db))

@app.route('/api/touch_simulator')
def touch_simulator():
    html_template = """
    <html>
    <head>
        <title>Android Automation Simulator</title>
        <style>
            body { font-family: Arial, sans-serif; background: #1e1e24; color: white; text-align: center; padding-top: 20px; }
            .controls { margin-bottom: 20px; background: #2c3e50; padding: 12px; display: inline-block; border-radius: 8px;}
            select { padding: 8px; font-size: 14px; margin: 0 10px; border-radius: 4px; border: none; cursor: pointer;}
            .phone { width: 320px; height: 530px; background: #000; border: 12px solid #333; border-radius: 35px; display: inline-block; position: relative; box-shadow: 0px 0px 20px #000; text-align: left; overflow: hidden;}
            .screen { background: #fff; width: 100%; height: 100%; color: #333; padding: 15px; box-sizing: border-box; font-size: 14px; }
            .chat-bubble { background: #e2f7cb; padding: 10px; border-radius: 10px; margin-bottom: 15px; max-width: 85%; line-height: 1.4; border: 1px solid #d4edda; }
            .file-box { background: #f8d7da; border: 2px dashed #dc3545; padding: 12px; border-radius: 8px; margin-top: 10px; cursor: pointer; font-weight: bold; color: #721c24; text-align: center; }
            .alert-overlay { display: none; position: absolute; top: 0; left: 0; width: 100%; height: 100%; background: rgba(231, 76, 60, 0.95); color: white; text-align: center; padding: 40px 20px; box-sizing: border-box; z-index: 10; }
        </style>
    </head>
    <body>
        <h2>🤖 Android Accessibility API - Multi-Lingual Safety Demo</h2>
        
        <div class="controls">
            <label>📍 Select State: </label>
            <select id="stateSelect">
                <option value="Rajasthan">Rajasthan</option><option value="Delhi">Delhi</option>
                <option value="Maharashtra">Maharashtra</option><option value="Uttar Pradesh">Uttar Pradesh</option>
                <option value="Gujarat">Gujarat</option><option value="Punjab">Punjab</option>
                <option value="West Bengal">West Bengal</option><option value="Tamil Nadu">Tamil Nadu</option>
                <option value="Andhra Pradesh">Andhra Pradesh</option><option value="Karnataka">Karnataka</option>
                <option value="Kerala">Kerala</option>
            </select>
            
            <label>🗣️ Language: </label>
            <select id="langSelect" onchange="changeLanguage()">
                <option value="Hindi">Hindi (हिंदी)</option><option value="English">English</option>
                <option value="Marathi">Marathi (मराठी)</option><option value="Gujarati">Gujarati (ગુજરાતી)</option>
                <option value="Punjabi">Punjabi (ਪੰਜਾਬੀ)</option><option value="Tamil">Tamil (தமிழ்)</option>
                <option value="Telugu">Telugu (తెలుగు)</option><option value="Bengali">Bengali (বাংলা)</option>
                <option value="Kannada">Kannada (ಕನ್ನಡ)</option><option value="Malayalam">Malayalam (മലയാളം)</option>
            </select>
        </div>
        <br>

        <div class="phone">
            <div class="screen">
                <div style="background: #075e54; color: white; padding: 10px; margin: -15px -15px 15px -15px; font-weight: bold;" id="chatHeader">💬 WhatsApp - Unknown Sender</div>
                <div class="chat-bubble" id="chatBody">
                    Ram-Ram bhai! Apka 25 Lakh ka inaam nikla hai. Niche di gayi sarkari file ko abhi install karein.
                    <div class="file-box" onclick="triggerAutoScan()">📥 Free_Lottery_Prize.apk</div>
                </div>
            </div>
            <div id="alertScreen" class="alert-overlay">
                <h1 style="font-size: 50px; margin-top: 30px;">🚨</h1>
                <h2 id="alertTitle">KHATRA! (DANGER)</h2>
                <hr style="border-color: white;">
                <p style="font-size: 16px; font-weight: bold; margin-top: 20px;" id="alertDesc">Hamare Cyber Cell System ne is touch ko automatic scan kar liya hai.</p>
                <p id="alertAction">⚠️ Kripya is file ko install mat kijiye!</p>
            </div>
        </div>

        <script>
            const translations = {
                Hindi: { header: "💬 WhatsApp - Unknown Sender", chat: "Ram-Ram bhai! Apka 25 Lakh ka inaam nikla hai. Niche di gayi sarkari file ko abhi install karein.", title: "KHATRA! (DANGER)", desc: "Hamare Cyber Cell System ne is touch ko automatic scan kar liya hai.", action: "⚠️ Kripya is file ko install mat kijiye!", speech: "Rukiye! Kripya dhyan dein. Jaise hi aapne touch kiya, hamare system ne pakad liya hai ki ye ek fraud file hai. Ise kholne se aapka bank khata khali ho sakta hai.", langCode: "hi-IN" },
                English: { header: "💬 WhatsApp - Unknown Sender", chat: "Hello friend! You have won a 25 Lakh Lottery. Kindly install the government file given below to claim it.", title: "DANGER DETECTED!", desc: "Our Cyber Cell Safety Protocol has intercepted this malicious zero-touch installation.", action: "⚠️ Please DO NOT install or run this application!", speech: "Stop! Please pay attention. As soon as you touched the file, our background threat scanner identified it as a cyber scam. Do not proceed.", langCode: "en-US" },
                Marathi: { header: "💬 WhatsApp - अनोळखी नंबर", chat: "राम-राम भाऊ! तुमची २५ लाखांची लॉटरी लागली आहे. ती मिळवण्यासाठी खाली दिलेली सरकारी फाईल आत्ताच इन्स्टॉल करा.", title: "धोका आढळला!", desc: "आमच्या सायबर सेल सिस्टमने हा ऑटोमॅटिक स्पर्श स्कॅन केला आहे.", action: "⚠️ कृपया ही फाईल इन्स्टॉल करू नका!", speech: "थांबा! कृपया लक्ष द्या. तुम्ही फाईलला स्पर्श करताच आमच्या सिस्टमने ओळखले आहे ki हा एक सायबर फ्रॉड आहे.", langCode: "mr-IN" },
                Gujarati: { header: "💬 WhatsApp - અજ્ઞાત નંબર", chat: "રામ-રામ ભાઈ! તમારી ૨૫ લાખની લોટરી લાગી છે. તેને મેળવવા માટે નીચે આપેલી સરકારી ફાઈલ અત્યારે જ ઈન્સ્ટોલ કરો.", title: "ખતરો જણાયો!", desc: "અમારી સાયબર સેલ સિસ્ટમે આ ટચને ઓટોમેટિક સ્કેન કરી લીધો છે.", action: "⚠️ કૃપા કરીને આ ફાઈલ ઇન્સ્ટોલ કરશો નહીં!", speech: "ઊભા રહો! કૃપા કરીને ધ્યાન આપો. તમે જેવો ટચ કર્યો કે તરત જ અમારી સિસ્ટમે પકડી લીધું છે કે આ એક ફ્રોડ ફાઈલ છે.", langCode: "gu-IN" },
                Punjabi: { header: "💬 WhatsApp - ਅਣਜਾਣ ਨੰਬਰ", chat: "ਸਤਿ ਸ੍ਰੀ ਅਕਾਲ ਭਾਈ! ਤੁਹਾਡੀ 25 ਲੱਖ ਦੀ ਲਾਟਰੀ ਨਿਕਲੀ ਹੈ। ਦਾਅਵਾ ਕਰਨ ਲਈ ਹੇਠਾਂ ਦਿੱਤੀ ਸਰਕਾਰੀ ਫਾਈਲ ਹੁਣੇ ਇੰਸਟਾਲ ਕਰੋ।", title: "ਖਤਰਾ ਪਾਇਆ ਗਿਆ!", desc: "ਸਾਡੇ ਸਾਈਬਰ ਸੈੱਲ ਸਿਸਟਮ ਨੇ ਇਸ ਟਚ ਨੂੰ ਆਟੋਮੈਟਿਕ ਸਕੈน ਕਰ ਲਿਆ ਹੈ।", action: "⚠️ ਕਿਰਪာ ਕਰਕੇ ਇਸ ਫਾਈਲ ਨੂੰ ਇੰਸਟਾਲ ਨਾ ਕਰੋ!", speech: "ਰੁਕੋ! ਕਿਰਪာ ਕਰਕੇ ਧਿਆਨ ਦਿਓ। ਜਿਵੇਂ ਹੀ ਤੁਸੀਂ ਟਚ ਕੀਤਾ, ਸਾਡੇ ਸਿਸਟਮ ਨੇ ਫੜ ਲਿਆ ਹੈ ਕਿ ਇਹ ਇੱਕ ਫਰਾਡ ਫਾਈਲ ਹੈ।", langCode: "pa-IN" },
                Tamil: { header: "💬 WhatsApp - தெரியாத எண்", chat: "வணக்கம் அண்ணா! உங்களுக்கு 25 லட்சம் லாட்டரி கிடைத்துள்ளது. அதை பெற கீழே உள்ள அரசு கோப்பை உடனே இன்ஸ்டால் செய்யவும்.", title: "ஆபத்து கண்டறியப்பட்டது!", desc: "எங்கள் சைபர் செல் சிஸ்டம் இந்த டச்-ஐ தானாகவே ஸ்கேன் செய்துவிட்டது.", action: "⚠️ தயவுசெய்து இந்த கோப்பை இன்ஸ்டால் செய்ய வேண்டாம்!", speech: "நில்லுங்கள்! தயவுசெய்து கவனிக்கவும். நீங்கள் தொட்ட உடனே இது ஒரு மோசடி கோப்பு என்பதை எங்கள் கணினி கண்டறிந்துவிட்டது.", langCode: "ta-IN" },
                Telugu: { header: "💬 WhatsApp - తెలియని నంబర్", chat: "ನಮಸ್ಕಾರ ಭయ్యా! మీకు 25 లక్షల లాటరీ వచ్చింది. దాన్ని క్లెయిమ్ చేయడానికి క్రింద ఇచ్చిన ప్రభుత్వ ఫైల్‌ను ఇప్పుడే ఇన్‌స్టాల్ చేయండి.", title: "ప్రమాదం కనుగొనబడింది!", desc: "మా సైబర్ సెల్ సిസ്റ്റమ్ ఈ టచ్‌ను ఆటోమేటిక్‌గా స్కాన్ చేసింది.", action: "⚠️ దయచేసి ఈ ఫೈల్‌ను ఇన్‌స్టాల్ చేయకండి!", speech: "ఆగండి! దయచేసి గమనించండి. మీరు టచ్ చేయగానే ఇది ఫ్రాడ్ ఫైల్ అని మా సిస్టమ్ పసిగట్టింది.", langCode: "te-IN" },
                Bengali: { header: "💬 WhatsApp - অজানা নম্বর", chat: "রাম-রাম ভাই! আপনার ২৫ লাখ টাকার লটারি লেগেছে। এটি পাওয়ার জন্য নিচে দেওয়া সরকারি ফাইলটি এখনই ইনস্টল করুন।", title: "বিপদ সনাক্ত হয়েছে!", desc: "আমাদের সাইবার সেল সিস্টেম এই টাচটি স্বয়ংক্রিয়ভাবে স্ক্যান করেছে।", action: "⚠️ অনুগ্রহ করে এই ফাইলটি ইনস্টল করবেন না!", speech: "থামুন! অনুগ্রহ করে মনোযোগ দিন। আপনি স্পর্শ করা মাত্রই আমাদের সিস্টেম ধরে ফেলেছে যে এটি একটি জাল ফাইল।", langCode: "bn-IN" },
                Kannada: { header: "💬 WhatsApp - ಅಪರಿಚಿತ ಸಂಖ್ಯೆ", chat: "ನಮಸ್ಕಾರ ಬ್ರದರ್! ನಿಮಗೆ 25 ಲಕ್ಷ ಲಾಟರಿ ಬಂದಿದೆ. ಅದನ್ನು ಪಡೆಯಲು ಕೆಳಗೆ ನೀಡಲಾದ ಸರ್ಕಾರಿ ಫೈಲ್ ಅನ್ನು ಈಗಲೇ ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಿ.", title: "ಅಪಾಯ ಪತ್ತೆಯಾಗಿದೆ!", desc: "ನಮ್ಮ ಸೈಬರ್ ಸೆಲ್ ಸিস্টಮ್ ಈ ಟಚ್ ಅನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಸ್ಕ್ಯಾನ್ ಮಾಡಿದೆ.", action: "⚠️ ದಯವಿಟ್ಟು ಈ ಫೈಲ್ ಅನ್ನು ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಬೇಡಿ!", speech: "ನಿಲ್ಲಿಸಿ! ದಯವಿಟ್ಟು ಗಮನಿಸಿ. ನೀವು ಸ್ಪರ್ಶಿಸಿದ ತಕ್ಷಣ ಇದು ವಂಚನೆಯ ಫೈಲ್ ಎಂದು ನಮ್ಮ ಸಿಸ್ಟಮ್ ಪತ್ತೆಹಚ್ಚಿದೆ.", langCode: "kn-IN" },
                Malayalam: { header: "💬 WhatsApp - അപരിചിത നമ്പർ", chat: "നമസ്കാരം ഭായ്! നിങ്ങൾക്ക് 25 ലക്ഷം ലോട്ടറി അടിച്ചിരിക്കുന്നു. അത് ലഭിക്കാൻ താഴെ നൽകിയിരിക്കുന്ന സർക്കാർ ഫയൽ ഇപ്പോൾ ഇൻസ്റ്റാൾ ചെയ്യുക.", title: "അപകടം കണ്ടെത്തി!", desc: "ഞങ്ങളുടെ സൈബർ സെൽ സിസ്റ്റം ഈ ടച്ച് സ്വയമേവ സ്കാൻ ചെയ്തു കഴിഞ്ഞു.", action: "⚠️ ദയവായി ഈ ഫയൽ ഇൻസ്റ്റാൾ ചെയ്യരുത്!", speech: "നിൽക്കൂ! ദയവായി ശ്രദ്ധിക്കുക. നിങ്ങൾ തൊട്ട ഉടൻ തന്നെ ഇതൊരു വ്യാജ ഫയലാണെന്ന് ഞങ്ങളുടെ സിസ്റ്റം കണ്ടെത്തി.", langCode: "ml-IN" }
            };

            function changeLanguage() {
                let lang = document.getElementById('langSelect').value;
                document.getElementById('chatHeader').innerText = translations[lang].header;
                document.getElementById('chatBody').innerHTML = translations[lang].chat + `<div class="file-box" onclick="triggerAutoScan()">📥 Free_Lottery_Prize.apk</div>`;
                document.getElementById('alertTitle').innerText = translations[lang].title;
                document.getElementById('alertDesc').innerText = translations[lang].desc;
                document.getElementById('alertAction').innerText = translations[lang].action;
            }

            function triggerAutoScan() {
                let state = document.getElementById('stateSelect').value;
                let lang = document.getElementById('langSelect').value;
                document.getElementById('alertScreen').style.display = 'block';
                
                fetch('/api/scan', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ input_data: 'WhatsApp Multi-Lang Malware Blocked', state: state, language: lang })
                });

                window.speechSynthesis.cancel();
                let speech = new SpeechSynthesisUtterance(translations[lang].speech);
                speech.lang = translations[lang].langCode;
                speech.rate = 0.85;
                window.speechSynthesis.speak(speech);
            }
        </script>
    </body>
    </html>
    """
    return render_template_string(html_template)

@app.route('/api/keypad_advanced')
def keypad_advanced_simulator():
    html_template = """
    <html>
    <head>
        <title>Keypad Automation Simulator</title>
        <style>
            body { font-family: Arial, sans-serif; background: #2c3e50; color: white; text-align: center; padding-top: 20px; }
            .controls { margin-bottom: 10px; background: #34495e; padding: 10px; display: inline-block; border-radius: 8px;}
            select { padding: 6px; font-size: 14px; margin: 0 10px; border-radius: 4px;}
            .keypad-phone { width: 240px; height: 460px; background: #222; border: 8px solid #555; border-radius: 20px; display: inline-block; padding: 15px; box-shadow: 0px 10px 20px #000; position: relative; margin-top: 10px; }
            .screen { background: #7f8c8d; width: 100%; height: 150px; border: 4px solid #111; border-radius: 5px; color: #000; padding: 8px; box-sizing: border-box; font-weight: bold; font-family: monospace; overflow: hidden; font-size: 12px; text-align: left;}
            .buttons { margin-top: 15px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; }
            .btn { background: #333; color: white; padding: 10px; border-radius: 5px; text-align: center; font-size: 13px; border: 1px solid #444; }
            .btn-green { background: #27ae60; font-weight: bold; }
            .btn-red { background: #c0392b; font-weight: bold; }
            .incoming-call-alert { display: none; position: absolute; top: 15px; left: 15px; width: 240px; height: 150px; background: #ff3333; color: white; text-align: center; box-sizing: border-box; padding-top: 30px; animation: blink 1s infinite; border-radius: 5px; z-index: 5; }
            @keyframes blink { 0% { background: #ff3333; color: white; } 50% { background: #000; color: #ff3333; } }
        </style>
    </head>
    <body>
        <h2>📟 Keypad Phone - No-Read Cyber Defense System</h2>
        
        <div class="controls">
            <label>📍 State: </label>
            <select id="stateSelectKey">
                <option value="Rajasthan">Rajasthan</option><option value="Delhi">Delhi</option>
                <option value="Maharashtra">Maharashtra</option><option value="Uttar Pradesh">Uttar Pradesh</option>
                <option value="Gujarat">Gujarat</option><option value="Punjab">Punjab</option>
                <option value="West Bengal">West Bengal</option><option value="Tamil Nadu">Tamil Nadu</option>
            </select>
            
            <label>🗣️ Language: </label>
            <select id="langSelectKey">
                <option value="Hindi">Hindi (हिंदी)</option><option value="English">English</option>
                <option value="Marathi">Marathi (मराठी)</option><option value="Gujarati">Gujarati (ગુજરાતી)</option>
                <option value="Punjabi">Punjabi (ਪੰਜਾਬੀ)</option><option value="Tamil">Tamil (தமிழ்)</option>
                <option value="Telugu">Telugu (తెలుగు)</option><option value="Bengali">Bengali (বাংলা)</option>
            </select>
        </div>
        <br>

        <div class="keypad-phone">
            <div id="phoneScreen" class="screen">
                ✉️ 1 New SMS:<br>
                "🎁 25 Lakh Lottery Win! Contact Bank..."
                <br><br>
                <span style="color: #c0392b; font-size: 10px;">[Press 5 to Report]</span>
            </div>
            
            <div id="flashCall" class="incoming-call-alert">
                📞 CALL FROM:<br>
                <b>CYBER CELL HQ</b><br>
                <small>⚡ Urgent Safety Call</small>
            </div>
            
            <div class="buttons">
                <div class="btn">L-Soft</div><div class="btn" style="background:#f39c12; color:black;">▲</div><div class="btn">R-Soft</div>
                <div class="btn btn-green" id="greenBtn" onclick="answerCall()" style="opacity: 0.4; cursor: not-allowed;">🟢</div>
                <div class="btn">▼</div>
                <div class="btn btn-red" onclick="resetSim()">🔴</div>
                <div class="btn">1</div><div class="btn">2</div><div class="btn">3</div>
                <div class="btn">4</div><div class="btn" style="background: #e74c3c; font-weight: bold; cursor: pointer; font-size:11px;" onclick="autoReport()">5 (Report)</div><div class="btn">6</div>
                <div class="btn">7</div><div class="btn">8</div><div class="btn">9</div>
                <div class="btn">*</div><div class="btn">0</div><div class="btn">#</div>
            </div>
        </div>

        <script>
            let callActive = false;
            
            const keypadAudio = {
                Hindi: { ring: "Trin Trin! Cyber cell call.", langCode: "hi-IN", officer: "Ram-Ram ji! Cyber Crime Branch se baat kar rahe hain. Aapne jo message report kiya hai, wo ek dhoka-dhadi hai. Kripya dhyan dein, bank se koi aadmi phone kare toh unhe apna angootha ya koi number mat batana. Aapకా paisa surakshit hai." },
                English: { ring: "Ring Ring! Automated Cyber Cell Response.", langCode: "en-US", officer: "Greetings from the National Cyber Crime Bureau. The fraud message you just reported has been successfully blocked. Do not share any OTP or bank passwords with stranger callers. Your account is secured." },
                Marathi: { ring: "ट्रिन ट्रिन! सायबर सेल कॉल.", langCode: "mr-IN", officer: "राम-राम जी! सायबर क्राईम ब्रँचमधून बोलत आहोत. तुम्ही रिपोर्ट केलेला मेसेज पूर्णपणे फ्रॉड आहे. कृपया कोणालाही तुमचा ओटीपी किंवा बँक नंबर सांगू नका. तुमचे पैसे सुरक्षित आहेत." },
                Gujarati: { ring: "ટ્રિન ટ્રિન! સાયબર સેલ કોલ.", langCode: "gu-IN", officer: "રામ-રામ જી! સાયબર ક્રાઈમ બ્રાન્ચમાંથી વાત કરીએ છીએ. તમે જે મેસેજ રિપોર્ટ કર્યો છે તે તદ્દન ફ્રોડ છે. કોઈને ઓટીપી આપશો નહીં." },
                Punjabi: { ring: "ਟ੍ਰਿਨ ਟ੍ਰਿਨ! ਸਾਈਬਰ ਸੈੱល ਕਾਲ.", langCode: "pa-IN", officer: "ਸਤਿ ਸ੍ਰੀ ਅਕਾਲ ਜੀ! ਸਾਈਬਰ ਕਰਾਈਮ ਬ੍ਰਾਂਚ ਤੋਂ ਬੋਲ ਰਹେ ਹਾਂ। ਤੁਹਾਡਾ ਰਿਪੋਰਟ ਕੀਤਾ ਮੈਸੇਜ ਫਰਾਡ ਹੈ, ਕਿਸੇ ਨੂੰ ਬੈਂਕ ਖਾਤੇ ਦੀ ਜਾਣਕਾਰੀ ਨਾ ਦਿਓ।" },
                Tamil: { ring: "ரிங் ரிங்! சைபர் செல் அழைப்பு.", langCode: "ta-IN", officer: "வணக்கம்! சைபர் க்ரைம் பிரிவில் இருந்து பேசுகிறோம். நீங்கள் புகாரளித்த செய்தி முற்றிலும் மோசடியானது. உங்கள் ரகசிய எண்களை யாருக்கும் பகிர வேண்டாம்." },
                Telugu: { ring: "రింగ్ రింగ్! சைபர் செல் கால்.", langCode: "te-IN", officer: "నమస్కారం అండి! సైబర్ క్రైమ్ బ్రాంచ్ నుండి మాట్లాడుతున్నాము. మీరు రిపోర్ట్ చేసిన మెసేజ్ మోసం. ఎవరికీ బ్యాంక్ వివరాలు చెప్పకండి." },
                Bengali: { ring: "ট্রিং ট্রিং! সাইবার সেল কল.", langCode: "bn-IN", officer: "নমস্কার! সাইবার ক্রাইম ব্রাঞ্চ থেকে কল করা হয়েছে। আপনার রিপোর্ট করা মেসেজটি সম্পূর্ণ জাল। কাউকে ওটিপি দেবেন না।" }
            };

            function autoReport() {
                let state = document.getElementById('stateSelectKey').value;
                let lang = document.getElementById('langSelectKey').value;
                document.getElementById('phoneScreen').innerHTML = "⏳ Sending Helpline Alert...";
                
                fetch('/api/scan', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ input_data: 'Keypad Multi-Lang Helpline Feed', state: state, language: lang })
                });

                setTimeout(() => {
                    document.getElementById('flashCall').style.display = 'block';
                    document.getElementById('greenBtn').style.opacity = "1";
                    document.getElementById('greenBtn').style.cursor = "pointer";
                    callActive = true;
                    
                    window.speechSynthesis.cancel();
                    let ring = new SpeechSynthesisUtterance(keypadAudio[lang]?.ring || keypadAudio['English'].ring);
                    ring.lang = keypadAudio[lang]?.langCode || "en-US";
                    window.speechSynthesis.speak(ring);
                }, 2000);
            }

            function answerCall() {
                if(!callActive) return;
                let lang = document.getElementById('langSelectKey').value;
                document.getElementById('flashCall').style.background = "#27ae60";
                document.getElementById('flashCall').style.animation = "none";
                document.getElementById('flashCall').innerHTML = "🔊 SPEAKER ACTIVE";
                
                window.speechSynthesis.cancel();
                let speech = new SpeechSynthesisUtterance(keypadAudio[lang]?.officer || keypadAudio['English'].officer);
                speech.lang = keypadAudio[lang]?.langCode || "en-US";
                speech.rate = 0.85;
                window.speechSynthesis.speak(speech);
            }

            function resetSim() {
                window.speechSynthesis.cancel();
                location.reload();
            }
        </script>
    </body>
    </html>
    """
    return render_template_string(html_template)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)