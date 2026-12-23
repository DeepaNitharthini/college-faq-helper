
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    question = ""
    answer = ""

    if request.method == "POST":
        question = request.form.get("question", "").strip()
        user_question = question.lower()

        if "library" in user_question:
            answer = "📚 Our college library is open from 9 AM to 5 PM."

        elif "admission" in user_question:
            answer = "🎓 For admission details, please contact the college office."

        elif "exam" in user_question:
            answer = "📝 Exam schedules and timetables are available from your department."

        elif "fee" in user_question:
            answer = "💰 For fee details, please contact the college accounts office."

        elif "holiday" in user_question:
            answer = "🌴 Please check the college notice board for holiday announcements."

        elif "department" in user_question:
            answer = "🏫 Our college offers different departments. Contact the college office for details."

        elif "placement" in user_question:
            answer = "💼 For placement information, please contact your placement coordinator."

        elif "contact" in user_question:
            answer = "📞 Please contact the college office for official contact details."

        elif "hi" in user_question or "hello" in user_question:
            answer = "👋 Hello! Welcome to Campus Buddy. How can I help you?"

        elif "college" in user_question:
            answer = "🎓 Welcome to our college! Campus Buddy is always here to help you."

        else:
            answer = "🤔 Sorry! I don't know the answer yet. Please contact your college office."

    return render_template(
        "index.html",
        question=question,
        answer=answer
    )


if __name__ == "__main__":
    app.run(debug=True)
