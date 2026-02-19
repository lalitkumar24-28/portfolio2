import os
from flask import Flask, render_template, request, jsonify
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Resume Data
resume_data = {
    "name": "Lalit Kumar",
    "title": "Student Developer",
    "email": "subhamohanta02@gmail.com",
    "phone": "07853015114",
    "location": "Betnoti, India",
    "summary": "I am a passionate student developer with a strong foundation in modern web technologies and a keen interest in building scalable applications.",
    "skills": ["Python", "C++", "Java", "C", "HTML", "CSS", "MERN Stack", "MongoDB", "Express.js", "React", "Node.js"],
    "languages": ["Hindi", "English"],
    "education": [
        {
            "degree": "Bachelor of Technology in Computer Science and Engineering",
            "school": "Nist University",
            "period": "08/2024 - Present"
        },
        {
            "degree": "Intermediate",
            "school": "MPC Junior College, Baripada",
            "period": "08/2022 - 08/2024"
        },
        {
            "degree": "Matriculation",
            "school": "SJ Govt. High School, Joginuagan",
            "period": "05/2020 - 05/2022"
        }
    ],
    "experience": [
        {
            "role": "Student Developer",
            "company": "Academic Projects & Self-learning",
            "period": "08/2024 - Present",
            "description": "Focused on full-stack development and mastering the MERN stack."
        }
    ],
    "projects": [
        {
            "name": "Task Management App",
            "period": "12/2025 - 01/2026",
            "description": "Built a full-stack Task Management application using MERN stack. Implemented CRUD functionality, created REST APIs, and used MongoDB for database management.",
            "tech": "MongoDB, Express.js, React, Node.js, JavaScript"
        }
    ]
}

@app.context_processor
def inject_data():
    return dict(resume=resume_data)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/education')
def education():
    return render_template('education.html')

@app.route('/projects')
def projects():
    return render_template('projects.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get("message")
    if not user_message:
        return jsonify({"error": "No message provided"}), 400

    system_prompt = f"""
    You are an AI assistant for Lalit Kumar's portfolio website. 
    Use the following resume data to answer questions about him: {resume_data}.
    Be professional, concise, and helpful. If you don't know the answer based on the resume, say you don't know and suggest contacting him.
    """

    try:
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ],
            temperature=0.7,
            max_tokens=500
        )
        response_text = completion.choices[0].message.content
        return jsonify({"response": response_text})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
