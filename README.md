# Minimalist Dashboard Portfolio with AI Chatbot

A sleek, modern, and professional portfolio website built using Flask, HTML, and CSS. This project features a dashboard-style interface and an integrated AI chatbot powered by Groq (Llama 3.3) to help visitors learn more about the owner.

## 🚀 Features

- **Minimalist Dashboard UI**: A clean, dark-themed dashboard layout with a dedicated sidebar for navigation.
- **AI Chat Assistant**: An intelligent chatbot integrated using the Groq API, trained on resume data to answer professional queries.
- **Dynamic Content**: Powered by Flask and Jinja2 templates for easy maintenance and scalability.
- **Responsive Design**: Works seamlessly across desktops, tablets, and mobile devices.
- **Sectioned Content**: Organized sections for Overview, About, Education, Projects, and Contact.

## 🛠️ Tech Stack

- **Backend**: Python, Flask
- **AI Integration**: Groq API (Llama 3.3 70B)
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Environment**: python-dotenv for secure configuration

## 📦 Installation & Setup

1. **Clone the repository**:
   ```bash
   git clone <your-repository-url>
   cd portfoili2
   ```

2. **Install dependencies**:
   ```bash
   pip install flask groq python-dotenv pypdf
   ```

3. **Configure Environment Variables**:
   Create a `.env` file in the root directory and add your Groq API key:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

4. **Run the application**:
   ```bash
   python app.py
   ```

5. **View the website**:
   Open your browser and navigate to `http://127.0.0.1:5000`.

## 🚀 Deployment on Render

This project is ready to be deployed on [Render](https://render.com/).

### Option 1: Using render.yaml (Blueprint)
1. Push your code to a GitHub repository.
2. In Render, go to **Blueprints** and connect your repository.
3. Render will use the `render.yaml` file to set up the service.
4. **Crucial**: Go to the **Environment** tab of your new service and add your `GROQ_API_KEY`.

### Option 2: Manual Setup
1. Create a new **Web Service** on Render and connect your GitHub repo.
2. **Runtime**: `Python 3`
3. **Build Command**: `pip install -r requirements.txt`
4. **Start Command**: `gunicorn app:app`
5. **Environment Variables**: Add `GROQ_API_KEY` and set `FLASK_ENV` to `production`.

## 📁 Project Structure

```text
portfoili2/
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── chat.js
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── about.html
│   ├── education.html
│   ├── projects.html
│   └── contact.html
├── app.py
├── .env (Excluded from Git)
├── .gitignore
└── README.md
```

## 📄 License

This project is open-source and available for personal use.
