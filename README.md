# Simple Chatbot 2 – AI Chat Title Generation

A conversational AI application built with **Python, Streamlit, LangChain, LangGraph and OpenAI**. This project demonstrates how to build a chatbot with conversation threading, message history management and automatic AI-generated conversation titles.

Instead of displaying long thread IDs in the conversation sidebar, the application uses an OpenAI language model to generate meaningful titles based on the user's first message.

## Screenshots

### Chatbot Interface

![Chatbot Interface](screenshots/chatbot-interface.png)

### AI-Generated Conversation Titles

![Conversation Titles](screenshots/conversation-titles.png)

## Project Overview

Simple Chatbot 2 is an extension of a basic conversational chatbot. It introduces conversation management capabilities that make interacting with multiple chat sessions more organized.

The application combines LangGraph for managing conversational workflows, Streamlit for the user interface and OpenAI for generating intelligent responses and conversation titles.

### Key Features

- **AI-Powered Conversations:** Uses OpenAI models through LangChain to generate conversational responses.
- **Conversation Threading:** Creates unique thread IDs to identify and manage individual conversations.
- **Conversation History:** Maintains message history and retrieves previous conversations using LangGraph checkpointing.
- **Automatic Chat Title Generation:** Generates descriptive conversation titles based on the user's first message.
- **Dynamic Sidebar:** Displays generated conversation titles instead of UUIDs.
- **Multiple Conversations:** Allows users to create new conversations and switch between existing threads.
- **Streaming Responses:** Displays chatbot responses progressively using Streamlit's streaming capabilities.
- **Environment Variable Management:** Uses a `.env` file to securely manage API credentials.

## Technology Stack

| Technology    | Purpose                                             |
| ------------- | --------------------------------------------------- |
| Python        | Primary programming language                        |
| Streamlit     | Frontend and user interface                         |
| LangChain     | LLM integration and model invocation                |
| LangGraph     | Conversational workflow and state management        |
| OpenAI API    | Generates chatbot responses and conversation titles |
| MemorySaver   | In-memory conversation checkpointing                |
| python-dotenv | Environment variable management                     |

## Project Architecture

The application follows a modular structure, separating the frontend, main chatbot workflow and title-generation functionality.

```text
simple-chatbot2-chat-title-generation/
│
├── app.py
│   └── Streamlit frontend and conversation management
│
├── agentic_chatbot_backend.py
│   └── LangGraph chatbot workflow and checkpointing
│
├── title_generator.py
│   └── AI-powered conversation title generation
│
├── requirements.txt
│   └── Project dependencies
│
├── .gitignore
│   └── Excluded files and directories
│
└── .env
    └── Environment variables (not committed to GitHub)
```

### How It Works

**1. Main Chatbot Workflow**

The `agentic_chatbot_backend.py` module defines the LangGraph workflow.

It uses a `ChatState` structure to manage conversation messages and an `add_messages` reducer to update the message history.

A chat node sends the conversation messages to the OpenAI model and returns the generated response.

The graph is compiled with `MemorySaver` to support conversation checkpointing.

**2. Conversation Management**

The `app.py` module handles the Streamlit interface.

It manages:

- Generating unique conversation thread IDs.
- Creating new conversations.
- Switching between existing conversations.
- Loading previously checkpointed messages.
- Maintaining the current message history.
- Displaying conversations in the sidebar.

**3. Automatic Chat Title Generation**

The `title_generator.py` module handles title generation independently of the main LangGraph workflow.

When a user submits the first message in a conversation, the frontend calls the `generate_chat_title()` function.

The function sends the user's message to OpenAI using LangChain's `ChatOpenAI` integration.

The model generates a short, descriptive title with a maximum of six words.

The generated title is then stored in Streamlit's session state and associated with its corresponding thread ID.

Subsequent messages in the same conversation do not trigger another title-generation request.

## Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/elnurrain7/simple-chatbot2-chat-title-generation.git
```

Navigate into the project directory:

```bash
cd simple-chatbot2-chat-title-generation
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment.

**Windows:**

```bash
venv\Scripts\activate
```

**macOS / Linux:**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

Install the required Python packages:

```bash
python -m pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project's root directory.

Add your OpenAI API key:

```env
OPENAI_API_KEY=your_openai_api_key
```

Replace the placeholder with your actual API key.

**Important:** Never commit your `.env` file or expose your API key publicly.

### 5. Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your default browser.

## Application Workflow

The conversation management process follows this sequence:

1. The user starts a new conversation.
2. The application generates a unique thread ID.
3. The user submits their first message.
4. The title generator sends the message to OpenAI.
5. OpenAI returns a meaningful conversation title.
6. The frontend associates the title with the current thread ID.
7. The main LangGraph chatbot processes the user's message.
8. The chatbot streams its response to the frontend.
9. The sidebar displays the generated conversation title.

## Current Limitations

This project currently uses in-memory storage.

- `MemorySaver` manages conversation checkpoints in memory.
- `st.session_state` manages conversation titles and frontend state.
- Conversation titles are not permanently stored in a database.
- Conversation checkpoints are not designed to survive application process restarts.

Database-backed persistence and more advanced conversation management can be introduced in future iterations.

## Future Improvements

Potential improvements include:

- Integrating a persistent database for conversation history and titles.
- Implementing long-term conversation memory.
- Improving conversation title generation.
- Adding conversation deletion and renaming functionality.
- Introducing user authentication and individual chat histories.
- Exploring more advanced LangGraph workflows.

## Learning Objectives

This project demonstrates practical implementation of:

- Building conversational applications with LangChain and LangGraph.
- Integrating OpenAI models into Python applications.
- Managing conversation state and message history.
- Working with unique conversation identifiers.
- Separating application responsibilities into independent Python modules.
- Building interactive interfaces with Streamlit.
- Implementing AI-powered features through independent LLM invocations.

## Author

**Muhammad Nurrain**

Python Developer | AI & Automation Enthusiast | Web Application Developer

GitHub: [@elnurrain7](https://github.com/elnurrain7)

---

_Built as part of my continuous learning and practical exploration of the LangChain and LangGraph ecosystem._
