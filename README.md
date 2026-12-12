# 🎫 AI Support Ticket Management Assistant

An AI-powered chatbot application that helps users create, retrieve, update, and track support tickets using natural language. The application uses Gemini AI function calling, MongoDB for data storage, and Streamlit for the interactive user interface.

## 🚀 Live Demo

**Live Application:** [AI Support Ticket Management Assistant](https://ai-support-ticket-assistant-z2afizwby4vqrrsr3apwc3.streamlit.app/)

## 📌 Project Overview

The AI Support Ticket Management Assistant simplifies customer support operations by allowing users to manage support tickets through a conversational AI chatbot.

Users can describe their issues in natural language, and the AI assistant understands their requests and performs the required ticket operations using function calling.

## ✨ Features

- **Create Tickets:** Create support tickets by providing name, issue description, and priority.
- **Retrieve Tickets:** Retrieve complete ticket information using a unique Ticket ID.
- **Update Tickets:** Update ticket details, priority, and status.
- **Track Tickets:** Check the current status of a support ticket.
- **Follow-up Questions:** Ask users for missing information before creating tickets.
- **Ticket Dashboard:** View total tickets and ticket status summaries.
- **Database Integration:** Store and manage ticket records using MongoDB.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Streamlit | Web application and chatbot interface |
| Gemini AI | Natural language understanding and function calling |
| MongoDB Atlas | Cloud database |
| PyMongo | MongoDB connectivity |
| Pandas | Dashboard data handling |
| Python-dotenv | Environment variable management |

## 🏗️ Project Structure

```text
AI-Support-Ticket-Assistant/
│
├── app.py
├── ai_assistant.py
├── database.py
├── ticket_functions.py
├── test_ai.py
├── test_tickets.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/HariniThiyagarajan-2712/AI-Support-Ticket-Assistant.git
```

### 2. Navigate to the Project Folder

```bash
cd AI-Support-Ticket-Assistant
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project root directory.

Add the following variables:

```env
GEMINI_API_KEY=your_gemini_api_key
MONGODB_USERNAME=your_mongodb_username
MONGODB_PASSWORD=your_mongodb_password
MONGODB_HOST=your_mongodb_host
DB_NAME=support_ticket_db
```

**Note:** Never upload your `.env` file or API keys to GitHub.

### 7. Run the Application

```bash
streamlit run app.py
```

## 💬 Example Chat Interactions

**Create a Ticket**

User: My name is Harini. I have a login issue. Priority is High. Please create a ticket.

AI Assistant: Creates a ticket and returns a unique Ticket ID.

**Retrieve a Ticket**

User: Show my ticket details for TKT-XXXXXXXX.

**Update a Ticket**

User: Update ticket TKT-XXXXXXXX status to In Progress.

**Track a Ticket**

User: Track ticket TKT-XXXXXXXX.

## 📊 Dashboard

The dashboard displays:

- Total Tickets
- Open Tickets
- In Progress Tickets
- Resolved Tickets
- Complete Support Ticket Records

## 🔐 Security

- API keys and database credentials are stored in environment variables and Streamlit Secrets.
- Sensitive configuration files are excluded from Git using `.gitignore`.
- MongoDB Atlas is used for cloud-based data storage.

## 🌐 Deployment

The application is deployed using **Streamlit Community Cloud** and connected to a public GitHub repository.

## 👩‍💻 Author

**Harini T**

GitHub: [HariniThiyagarajan-2712](https://github.com/HariniThiyagarajan-2712)

---

⭐ If you find this project useful, feel free to explore the repository!
