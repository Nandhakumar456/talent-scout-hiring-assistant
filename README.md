# 🤖 TalentScout Hiring Assistant

## 📌 Project Overview
The TalentScout Hiring Assistant is an intelligent, LLM-powered chatbot built to automate the initial screening process for a fictional recruitment agency. The application seamlessly handles information gathering, dynamic technical interview generation, and secure data storage. 

It is designed to collect essential candidate details (such as contact information and technical expertise) and then instantly generate tailored technical questions based strictly on the candidate's declared tech stack.

## 🚀 Installation & Setup

### Prerequisites
- Python 3.9 or higher
- Git

### Installation Steps
1. **Clone the repository:**
   ```bash
   git clone <YOUR-GITHUB-REPOSITORY-URL>
   cd talent_scout_bot
Create and activate a virtual environment:
   python -m venv venv
# On Windows:
.\venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

Install the required dependencies:
pip install -r requirements.txt

Environment Variables:
Create a .env file in the root directory and add your Groq API key:
OPENAI_API_KEY="your_groq_api_key_here"
Run the Application:
streamlit run app.py
💻 Usage Guide
Launch the app and interact with the bot in the main chat interface.

Provide the requested information naturally (Name, Email, Phone, Experience, Location, Desired Role, and Tech Stack).

Once the Tech Stack is provided, the bot will transition to Interview Mode and ask 3-5 technical questions tailored to your specific tools/languages.

Type "EXIT" or "QUIT" at any time to gracefully end the conversation.

Recruiter Dashboard: Click the "Save Interview Data" button in the left sidebar to export the conversation log to a simulated JSON database.

🧠 Technical Architecture
Frontend Framework: Streamlit was chosen for its rapid deployment capabilities and clean, native chat UI components (st.chat_message, st.chat_input).

LLM Engine: The bot is powered by the Llama-3.1-8b-instant model via the Groq API, utilizing the standard openai Python client. This ensures lightning-fast inference times necessary for a real-time conversational interface.

Backend Data Handling: A simulated database mechanism was implemented using Python's native json library. Candidate data and conversation history are serialized and saved locally to simulated_database.json, ensuring compliance with basic data handling constraints without requiring a heavy SQL setup.

🎯 Prompt Design Strategy
The core intelligence of the bot relies on a strict, multi-phase System Prompt that acts as a state machine.

Phase 1 (Iterative Extraction): The prompt restricts the LLM from asking all seven required fields at once. Instead, it instructs the bot to extract information conversationally, 1-2 items at a time, ensuring a smooth user experience.

Phase 2 (Dynamic Generation): Once the Tech Stack entity is captured, the prompt forces a contextual shift. It maps the generated questions exclusively to the provided technologies, ensuring a tailored interview (e.g., asking Python questions only if Python is stated).

Phase 3 (Fallback & Exit): The prompt includes explicit fallback mechanisms to handle off-topic queries and keyword triggers ("EXIT") to gracefully conclude the chat.

⚠️ Challenges & Solutions
Challenge: Managing conversational memory and preventing the LLM from "forgetting" previously gathered information like the candidate's name or email.

Solution: Implemented Streamlit's st.session_state to maintain a persistent append-only list of the conversation history. The entire message array (System -> Assistant -> User) is passed to the LLM on every API call, ensuring perfect contextual awareness.

Challenge: API rate limits and billing constraints with standard OpenAI models.

Solution: Configured the OpenAI client's base_url to route through Groq's infrastructure, allowing the use of highly capable open-source models (Llama 3.1) with near-zero latency and no strict quota limits during the development and testing phases.