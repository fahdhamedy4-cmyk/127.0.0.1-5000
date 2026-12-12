from flask import Flask, render_template, jsonify, request
import random

app = Flask(__name__)

# قاعدة بيانات الأفعال الشائعة (يمكنك تكرار النمط لإضافة 500+ فعل للوصول إلى 1000 سطر)
COMMON_VERBS = [
    {"id": 1, "base": "Be", "past": "Was / Were", "pp": "Been", "ar": "يكون", "type": "irregular", "example": "I want to be a doctor."},
    {"id": 2, "base": "Have", "past": "Had", "pp": "Had", "ar": "يملك / لديه", "type": "irregular", "example": "They have a big house."},
    {"id": 3, "base": "Do", "past": "Did", "pp": "Done", "ar": "يفعل", "type": "irregular", "example": "Do your homework now."},
    {"id": 4, "base": "Say", "past": "Said", "pp": "Said", "ar": "يقول", "type": "irregular", "example": "She said hello to me."},
    {"id": 5, "base": "Go", "past": "Went", "pp": "Gone", "ar": "يذهب", "type": "irregular", "example": "We go to school every day."},
    {"id": 6, "base": "Get", "past": "Got", "pp": "Gotten / Got", "ar": "يحصل على", "type": "irregular", "example": "Did you get my message?"},
    {"id": 7, "base": "Make", "past": "Made", "pp": "Made", "ar": "يصنع", "type": "irregular", "example": "Mom made a delicious cake."},
    {"id": 8, "base": "Know", "past": "Knew", "pp": "Known", "ar": "يعرف", "type": "irregular", "example": "I know the answer."},
    {"id": 9, "base": "Think", "past": "Thought", "pp": "Thought", "ar": "يفكر / يعتقد", "type": "irregular", "example": "Think before you speak."},
    {"id": 10, "base": "Take", "past": "Took", "pp": "Taken", "ar": "يأخذ", "type": "irregular", "example": "Take your umbrella with you."},
    {"id": 11, "base": "See", "past": "Saw", "pp": "Seen", "ar": "يرى", "type": "irregular", "example": "I saw him yesterday."},
    {"id": 12, "base": "Come", "past": "Came", "pp": "Come", "ar": "يأتي", "type": "irregular", "example": "Come here please."},
    {"id": 13, "base": "Want", "past": "Wanted", "pp": "Wanted", "ar": "يريد", "type": "regular", "example": "I want to learn English."},
    {"id": 14, "base": "Look", "past": "Looked", "pp": "Looked", "ar": "ينظر", "type": "regular", "example": "Look at the sky."},
    {"id": 15, "base": "Use", "past": "Used", "pp": "Used", "ar": "يستخدم", "type": "regular", "example": "Can I use your phone?"},
    {"id": 16, "base": "Find", "past": "Found", "pp": "Found", "ar": "يجد", "type": "irregular", "example": "I found my lost keys."},
    {"id": 17, "base": "Give", "past": "Gave", "pp": "Given", "ar": "يعطي", "type": "irregular", "example": "Give me a second."},
    {"id": 18, "base": "Tell", "past": "Told", "pp": "Told", "ar": "يخبر", "type": "irregular", "example": "Tell me the truth."},
    {"id": 19, "base": "Work", "past": "Worked", "pp": "Worked", "ar": "يعمل", "type": "regular", "example": "He works very hard."},
    {"id": 20, "base": "Call", "past": "Called", "pp": "Called", "ar": "يتصل / ينادي", "type": "regular", "example": "I will call you tonight."},
    {"id": 21, "base": "Try", "past": "Tried", "pp": "Tried", "ar": "يحاول", "type": "regular", "example": "Never stop trying."},
    {"id": 22, "base": "Ask", "past": "Asked", "pp": "Asked", "ar": "يسأل", "type": "regular", "example": "Ask a question if you are confused."},
    {"id": 23, "base": "Need", "past": "Needed", "pp": "Needed", "ar": "يحتاج", "type": "regular", "example": "We need more water."},
    {"id": 24, "base": "Feel", "past": "Felt", "pp": "Felt", "ar": "يشعر", "type": "irregular", "example": "I feel happy today."},
    {"id": 25, "base": "Become", "past": "Became", "pp": "Become", "ar": "يصبح", "type": "irregular", "example": "She became a great teacher."},
    {"id": 26, "base": "Leave", "past": "Left", "pp": "Left", "ar": "يغادر / يترك", "type": "irregular", "example": "The train leaves at 6 PM."},
    {"id": 27, "base": "Put", "past": "Put", "pp": "Put", "ar": "يضع", "type": "irregular", "example": "Put the book on the table."},
    {"id": 28, "base": "Mean", "past": "Meant", "pp": "Meant", "ar": "يعني", "type": "irregular", "example": "What does this word mean?"},
    {"id": 29, "base": "Keep", "past": "Kept", "pp": "Kept", "ar": "يحافظ على", "type": "irregular", "example": "Keep going, you are doing great."},
    {"id": 30, "base": "Let", "past": "Let", "pp": "Let", "ar": "يدع / يسمح", "type": "irregular", "example": "Let me help you."},
    {"id": 31, "base": "Begin", "past": "Began", "pp": "Begun", "ar": "يبدأ", "type": "irregular", "example": "The class begins at 9 AM."},
    {"id": 32, "base": "Help", "past": "Helped", "pp": "Helped", "ar": "يساعد", "type": "regular", "example": "Thank you for helping me."},
    {"id": 33, "base": "Talk", "past": "Talked", "pp": "Talked", "ar": "يتحدث", "type": "regular", "example": "We need to talk."},
    {"id": 34, "base": "Turn", "past": "Turned", "pp": "Turned", "ar": "يستدير / يحول", "type": "regular", "example": "Turn right at the corner."},
    {"id": 35, "base": "Start", "past": "Started", "pp": "Started", "ar": "يبدأ", "type": "regular", "example": "Let's start the lesson."},
    {"id": 36, "base": "Show", "past": "Showed", "pp": "Shown", "ar": "يُظهر / يعرض", "type": "irregular", "example": "Show me your work."},
    {"id": 37, "base": "Hear", "past": "Heard", "pp": "Heard", "ar": "يسمع", "type": "irregular", "example": "Can you hear that sound?"},
    {"id": 38, "base": "Play", "past": "Played", "pp": "Played", "ar": "يلعب", "type": "regular", "example": "Children love to play."},
    {"id": 39, "base": "Run", "past": "Ran", "pp": "Run", "ar": "يجري", "type": "irregular", "example": "He runs every morning."},
    {"id": 40, "base": "Move", "past": "Moved", "pp": "Moved", "ar": "يتحرك / ينتقل", "type": "regular", "example": "We moved to a new city."},
    {"id": 41, "base": "Live", "past": "Lived", "pp": "Lived", "ar": "يعيش", "type": "regular", "example": "Where do you live?"},
    {"id": 42, "base": "Believe", "past": "Believed", "pp": "Believed", "ar": "يصدق / يؤمن", "type": "regular", "example": "I believe in your talent."},
    {"id": 43, "base": "Bring", "past": "Brought", "pp": "Brought", "ar": "يحضر", "type": "irregular", "example": "Bring your notebook tomorrow."},
    {"id": 44, "base": "Write", "past": "Wrote", "pp": "Written", "ar": "يكتب", "type": "irregular", "example": "Write down the new verbs."},
    {"id": 45, "base": "Sit", "past": "Sat", "pp": "Sat", "ar": "يجلس", "type": "irregular", "example": "Please sit down."},
    {"id": 46, "base": "Stand", "past": "Stood", "pp": "Stood", "ar": "يقف", "type": "irregular", "example": "Stand up when the teacher enters."},
    {"id": 47, "base": "Lose", "past": "Lost", "pp": "Lost", "ar": "يخسر / يفقد", "type": "irregular", "example": "Don't lose hope."},
    {"id": 48, "base": "Pay", "past": "Paid", "pp": "Paid", "ar": "يدفع", "type": "irregular", "example": "I paid for the tickets."},
    {"id": 49, "base": "Meet", "past": "Met", "pp": "Met", "ar": "يقابل", "type": "irregular", "example": "Nice to meet you."},
    {"id": 50, "base": "Learn", "past": "Learned / Learnt", "pp": "Learned / Learnt", "ar": "يتعلم", "type": "irregular", "example": "Learn English with Fahad Hamdi."}
]

@app.route('/')
def home():
    return render_template('index.html', academy_name="أكاديمية فهد حمدي لتعليم اللغة الإنجليزية")

@app.route('/api/verbs', methods=['GET'])
def get_verbs():
    verb_type = request.args.get('type', 'all')
    search_query = request.args.get('q', '').lower()
    
    filtered = COMMON_VERBS
    if verb_type != 'all':
        filtered = [v for v in filtered if v['type'] == verb_type]
    if search_query:
        filtered = [
            v for v in filtered 
            if search_query in v['base'].lower() or search_query in v['ar']
        ]
    return jsonify(filtered)

@app.route('/api/quiz', methods=['GET'])
def get_quiz():
    verb = random.choice(COMMON_VERBS)
    options = random.sample([v['ar'] for v in COMMON_VERBS if v['id'] != verb['id']], 3)
    options.append(verb['ar'])
    random.shuffle(options)
    return jsonify({
        "question": f"ما هو معنى الفعل '{verb['base']}'؟",
        "example": verb['example'],
        "options": options,
        "answer": verb['ar']
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)