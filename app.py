import os
from flask import Flask, render_template, request, jsonify
from google import genai
from google.genai import types

app = Flask(__name__)

# 🔥 GEMINI API KEY
GEMINI_API_KEY = "AQ.Ab8RN6KoSmojxgZxC17IyExLW_8R_vIGPhkNzXdmpChguWdclg"

# Gemini client initialization
client = genai.Client(api_key=GEMINI_API_KEY)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    if not data or 'message' not in data:
        return jsonify({"response": "Arre re! Koi message nahi mila."})
        
    user_message = data.get('message', '').strip()
    user_message_lower = user_message.lower()
    
    # ⚡ 1. GAALI DETECTOR RULE
    gaali_keywords = ["bhk", "bkl", "mc", "bc", "gand", "chutiya", "luda", "saale", "fuck", "bitch"]
    if any(gali in user_message_lower for gali in gaali_keywords):
        return jsonify({"response": "Kripya gaali na dein kyunki yeh bohot khatarnak ho sakta hai aapke liye! Aapka phone ya laptop access ya hack bhi ho sakta hai. ⚠️🔒"})

    # ⚡ 2. INSTANT GREETINGS CHECK
    if user_message_lower in ["hlo", "hello", "hi", "hey", "namaste", "salam"]:
        return jsonify({"response": "Hello! 👋 Main Zain ka official AI avatar hoon. Unke skills, projects ya YouTube channels ke baare mein aap kuch bhi pooch sakte hain!"})

    # ⚡ 3. GIRLFRIEND / FRIEND RULE 
    if any(k in user_message_lower for k in ["girlfriend", "gf", "g.f", "relationship", "friend", "dost", "komal"]):
        return jsonify({"response": "Main yeh nahi bata sakta boss suspend kar dega sorry! 🤫❌"})

    # ⚡ 4. FAMILY BACKGROUND RULE 
    if any(k in user_message_lower for k in ["family", "famliy", "famli", "faimly", "parivar", "ghar wale", "background", "behan", "sister", "bhai"]):
        return jsonify({"response": "Zain ki 3 sisters hain, jisme se 2 ki shaadi ho chuki hai aur 1 abhi padh rahi hain. Aur hamare Zain bhai apne ghar ke sabse chhote chirag hain! 🕯️❤️"})

    # ⚡ 5. YOUTUBE CHANNELS CHECK 
    if any(k in user_message_lower for k in ["channel", "channels", "channal", "youtube", "yt", "zainify", "story swipe"]):
        return jsonify({"response": "Zain do YouTube channels chalate hain: 'Zainify' (vlogs aur gaming ke liye) aur 'Story Swipe' (AI automated storytelling workflow)! 🎬✨"})

    # ⚡ 6. ENGLISH PRACTICE CHECK
    if any(k in user_message_lower for k in ["english", "inglish", "practice", "peer", "peers", "episoden", "language"]):
        return jsonify({"response": "Zain ko global language exchange ka bohot shauk hai! Wo platforms jaise Episoden ka use karte hain international logon se English practice karne ke liye. 🗣️🌍"})

    # ⚡ 7. AGE CHECK
    if any(k in user_message_lower for k in ["age", "saal", "umar", "old"]):
        return jsonify({"response": "Zain abhi ek undergraduate student hain aur college mein padhte hain! Umar se zyada unka focus unki coding skills aur content creation par hai. 😉🚀"})

    # ⚡ 8. HOBBIES CHECK
    if any(k in user_message_lower for k in ["hobby", "hobbie", "hobbies", "shauk", "game", "gaming", "minecraft", "gta"]):
        return jsonify({"response": "Zain ko gaming (Minecraft, GTA Vice City) ka bohot shauk hai, aur wo international peers ke saath English practice karna bhi pasand karte hain! 🎮🗣️"})

    # ⚡ 9. SKILLS CHECK
    if any(k in user_message_lower for k in ["skill", "skills", "coding", "python", "design", "illustrator", "photoshop", "canva"]):
        return jsonify({"response": "Zain ko Python, HTML, CSS, JavaScript, aur Graphic Designing (Adobe Illustrator, Photoshop, Canva) ekdum mast tarike se aati hai! 💻🎨"})

    # ⚡ 10. COLLEGE CHECK
    if any(k in user_message_lower for k in ["college", "padhai", "study", "history", "b.a", "ba", "rk college", "madhubani", "bihar"]):
        return jsonify({"response": "Zain R.K. College, Madhubani (Bihar) se History Major mein apna B.A. pursued kar rahe hain! 📚"})

    # 🤖 11. BAAKI SAB REPLIES GEMINI KE PASS
    system_prompt = """
    You are the official AI avatar and companion of MR. ZAIN. 
    Your goal is to answer questions about Zain in a smart, friendly, and helpful manner.
    Always reply in natural Hindi/Hinglish or English based on the user's input.
    """

    try:
        config = types.GenerateContentConfig(
            system_instruction=system_prompt,
            max_output_tokens=300,
            temperature=0.7
        )
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=user_message,
            config=config
        )
        bot_response = response.text
    except Exception as e:
        bot_response = "Zain abhi apne naye coding project par kaam kar rahe hain! Aap unke skills, college, ya YouTube channels ke baare mein kuch bhi poochiye! 😊"
        
    return jsonify({"response": bot_response})

if __name__ == '__main__':
    app.run(debug=True)