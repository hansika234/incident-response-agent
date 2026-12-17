🤖 INCIDENT RESPONSE AGENT

AI-Powered IT Incident Management Using Hindsight Memory

---

👥 Team Details

Team Members:

1. M. Hansika
2. M. Varnika
3. M. Keerthi
4. M. Manisha
5. M. Dharani
6. V. Sony

College:
Samskruti College of Engineering and Technology

---

🎯 Project Goal

To improve IT incident response by combining Artificial Intelligence with Hindsight Memory. The system helps IT teams analyze incidents, retrieve relevant past experiences, recommend possible solutions, and preserve verified resolutions for future use.

📌 Project Overview

Incident Response Agent is an AI-powered application designed to support IT teams in identifying, analyzing, and resolving technical incidents.

It uses Google Gemini AI to analyze incidents and Hindsight Cloud to retrieve and store useful information from previous incident experiences.

⚠️ Problem Statement

IT teams frequently face recurring technical issues such as server failures, database problems, network interruptions, and application errors.

Investigating these incidents can take considerable time, especially when previous solutions and experiences are not easily accessible.

💡 Proposed Solution

Our solution combines Gemini AI and Hindsight Memory to provide context-aware incident analysis.

The application retrieves relevant memories, analyzes the current incident, suggests possible root causes and resolution steps, and stores verified incident resolutions for future reference.

✨ Key Features

- AI-powered incident analysis
- Incident category identification
- Severity assessment
- Possible root cause analysis
- Recommended resolution steps
- Prevention suggestions
- Hindsight Memory retrieval
- Local incident storage using JSON
- Similar incident retrieval using TF-IDF
- Saving confirmed resolutions
- Incident history tracking

🛠️ Technologies Used

Technology| Purpose
Python| Core programming
Streamlit| User interface
Google Gemini API| AI-powered analysis
Hindsight Cloud| Long-term memory
Scikit-learn| Similarity search
JSON| Local incident storage
Python-dotenv| Environment configuration

🏗️ Project Structure

Incident_Response_Agent/
│
├── app.py
├── backend.py
├── ai_agent.py
├── memory.py
├── hindsight_memory.py
├── incident_manager.py
├── incident_data.json
├── requirements.txt
├── test_backend.py
├── test_ai.py
├── test_full_backend.py
└── test_hindsight.py

⚙️ Installation and Setup

Step 1: Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL

Step 2: Open the project folder

cd Incident_Response_Agent

Step 3: Install dependencies

pip install -r requirements.txt

Step 4: Configure API credentials

Create a ".env" file in the project folder:

GEMINI_API_KEY=your_gemini_api_key
HINDSIGHT_API_KEY=your_hindsight_api_key
HINDSIGHT_BASE_URL=https://api.hindsight.ai
HINDSIGHT_BANK_ID=incident-response-agent

Never upload your actual API keys to GitHub.

Step 5: Run the application

python -m streamlit run app.py

🔄 Working Process

1. User enters an IT incident description.
2. The system retrieves similar incidents from local memory.
3. Hindsight Cloud retrieves relevant previous memories.
4. Gemini AI analyzes the current incident using the available context.
5. The application displays the category, severity, possible root cause, recommended resolution steps, and prevention suggestions.
6. The user reviews and saves the verified resolution.
7. Incident information is stored for future retrieval.

🧠 Role of Hindsight Memory

Hindsight Memory enables the application to retain and retrieve information from previous incidents.

It helps the agent:

- Retrieve relevant past incident experiences.
- Use previous observations and resolutions as context.
- Preserve newly resolved incident information.
- Support future incident analysis with historical context.

🚀 Future Enhancements

- Integration with real-time monitoring tools.
- Automated incident alerts.
- Integration with IT service management platforms.
- Advanced incident prioritization.
- More detailed incident analytics.

🎓 Expected Impact

The project aims to reduce repetitive troubleshooting effort, improve access to previous incident knowledge, and support faster and more informed IT incident response.

---

Built with Python, Gemini AI, and Hindsight Memory.
https://drive.google.com/file/d/1jzeo5SC_xqnO_q9GIlXvif9_9W5_ZFRe/view?usp=drive_link
