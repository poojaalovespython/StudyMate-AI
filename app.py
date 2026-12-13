from flask import Flask, render_template, request, jsonify
import re
import random

app = Flask(__name__)

TOPICS = {
    "artificial intelligence": (
        "Artificial Intelligence (AI) is the ability of a computer system to perform tasks "
        "that usually need human intelligence, such as learning, problem-solving and understanding language.",
        "Example: a navigation app suggesting the fastest route."
    ),
    "machine learning": (
        "Machine Learning is a part of AI in which computers learn patterns from data and use those patterns "
        "to make predictions or decisions.",
        "Example: an email service learning to identify spam messages."
    ),
    "python": (
        "Python is a high-level programming language known for its readable syntax. It is used in web development, "
        "automation, data analysis and AI.",
        "Example: print('Hello, world!') displays a message."
    ),
    "database": (
        "A database is an organized collection of information that can be stored, searched and updated.",
        "Example: a college database can store student names, USNs and marks."
    ),
    "dbms": (
        "A Database Management System (DBMS) is software used to create, manage and access databases.",
        "Example: MySQL is a DBMS."
    ),
    "osi model": (
        "The OSI model is a seven-layer reference model that explains how data travels across a network. "
        "Its layers are Physical, Data Link, Network, Transport, Session, Presentation and Application.",
        "Example: when you open a website, network communication can be understood using these layers."
    ),
    "computer network": (
        "A computer network is a group of connected devices that share data and resources.",
        "Example: devices connected to the same Wi-Fi network form a small computer network."
    ),
    "data structure": (
        "A data structure is a way of organizing and storing data so it can be used efficiently.",
        "Example: a stack stores items using the Last In, First Out (LIFO) rule."
    ),
    "algorithm": (
        "An algorithm is a finite sequence of clear steps used to solve a problem.",
        "Example: a recipe is like an algorithm because it gives ordered steps to achieve a result."
    ),
    "operating system": (
        "An operating system is system software that manages computer hardware and software resources "
        "and provides services for applications.",
        "Example: Windows, Linux and Android are operating systems."
    )
}

QUIZZES = {
    "osi model": [
        ("How many layers are in the OSI model?", ["5", "6", "7", "8"], "7"),
        ("Which OSI layer is responsible for routing?", ["Physical", "Network", "Session", "Application"], "Network"),
        ("Which is the lowest OSI layer?", ["Application", "Transport", "Physical", "Network"], "Physical"),
    ],
    "python": [
        ("Which function displays output in Python?", ["echo()", "print()", "write()", "show()"], "print()"),
        ("Which symbol starts a Python comment?", ["//", "/*", "#", "<!--"], "#"),
        ("Which data type stores True or False?", ["str", "int", "bool", "list"], "bool"),
    ],
    "data structure": [
        ("Which structure follows LIFO?", ["Queue", "Stack", "Tree", "Graph"], "Stack"),
        ("Which structure follows FIFO?", ["Stack", "Queue", "Tree", "Graph"], "Queue"),
        ("Which data structure stores key-value pairs?", ["Array", "Stack", "Hash table", "Queue"], "Hash table"),
    ],
    "artificial intelligence": [
        ("What does AI stand for?", ["Automated Internet", "Artificial Intelligence", "Advanced Input", "Applied Information"], "Artificial Intelligence"),
        ("Which is an example of AI?", ["A plain light switch", "A spam filter", "A paper notebook", "A ruler"], "A spam filter"),
        ("Machine learning is a branch of what?", ["AI", "HTML", "Networking", "Operating systems"], "AI"),
    ]
}

def find_topic(text):
    lower = text.lower()
    for topic in sorted(TOPICS, key=len, reverse=True):
        if topic in lower:
            return topic
    return None

def summarize(text):
    cleaned = re.sub(r'\s+', ' ', text).strip()
    if len(cleaned) < 30:
        return ("Please paste a little more text (at least a few sentences) so I can make useful revision notes.")
    sentences = re.split(r'(?<=[.!?])\s+', cleaned)
    # A simple offline extractive summary: keep the first few sentences.
    selected = sentences[:min(4, len(sentences))]
    return "Quick revision notes:\n" + "\n".join(f"• {s}" for s in selected)

def make_quiz(topic):
    questions = QUIZZES.get(topic)
    if not questions:
        return ("I have ready-made quizzes for OSI model, Python, Data Structures and Artificial Intelligence. "
                "Ask: 'Create a quiz on OSI model'.")
    lines = ["Here is a quick practice quiz:"]
    for i, (q, options, answer) in enumerate(questions, 1):
        lines.append(f"{i}. {q}\n   " + " | ".join(options))
    lines.append("\nAnswer key: " + "; ".join(f"{i+1}. {q[2]}" for i, q in enumerate(questions)))
    return "\n".join(lines)

def study_plan(text):
    return (
        "Here is a simple 2-hour study plan:\n"
        "• 0–25 min: Read the topic and mark key ideas.\n"
        "• 25–30 min: Take a short break.\n"
        "• 30–60 min: Learn definitions and examples.\n"
        "• 60–70 min: Take a break.\n"
        "• 70–100 min: Practise questions without looking at notes.\n"
        "• 100–120 min: Review mistakes and revise key points.\n\n"
        "Tip: Replace the topic with the subject you are preparing for."
    )

def answer(message, mode):
    topic = find_topic(message)

    if mode == "summarize":
        return summarize(message)

    if mode == "quiz":
        return make_quiz(topic)

    if mode == "plan":
        return study_plan(message)

    if mode == "explain":
        if topic:
            definition, example = TOPICS[topic]
            return f"{topic.title()}\n\n{definition}\n\n{example}\n\nWant to learn another topic? Type its name."
        return (
            "I'm StudyMate, a small offline study assistant.\n\n"
            "I can explain these topics: AI, Machine Learning, Python, DBMS, Database, OSI Model, "
            "Computer Networks, Data Structures, Algorithms and Operating Systems.\n\n"
            "Try: 'Explain the OSI model' or choose Quiz, Summarize or Study Plan above."
        )

    return "Choose an option from the Help Me menu and try again."

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/api/chat")
def chat():
    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").strip()
    mode = (data.get("mode") or "explain").strip()

    if not message:
        return jsonify(error="Please type a question or paste your notes."), 400

    return jsonify(answer=answer(message, mode))

if __name__ == "__main__":
    app.run(debug=True)
