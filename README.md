# Immigration Assistant Agent 🛂

## Track: Concierge Agents 🛎️

### The Pitch 🎤

#### Problem 😫
Let's be honest: navigating immigration procedures is a headache. 🤯 It's overwhelming, complex, and stressful. You're stuck dealing with a maze of legal requirements, hunting down authoritative government sources, and trying to figure out what actually applies to *your* specific case. Finding accurate, up-to-date information feels like a full-time job! 📉

#### Solution 💡
Meet your new **Immigration Assistant Agent**! 🤝 This intelligent "Concierge Agent" is here to be your knowledgeable companion through the immigration journey. It doesn't just speak; it actively works for you:
1.  **Assesses** your specific situation and context. 🧐
2.  **Researches** authoritative government and legal sources in real-time to ensure you get the facts. 🕵️‍♂️
3.  **Synthesizes** all that complex info into clear, actionable advice you can actually understand. 📝

![Landing Page](docs/landing.png)

#### Value 💎
Say goodbye to the anxiety and endless hours of searching! 🕒 This agent reduces the burden by doing the heavy lifting for you. By using a smart multi-agent system, it ensures that every piece of advice is **verified** against official sources. It's like having a helpful expert by your side, giving you a reliable starting point for your immigration journey. 🚀

---

## The Implementation 🛠️

### Architecture 🏗️
We built this using a **Multi-Agent System** powered by Google's Gemini 2.5 Flash model and the Agent Development Kit (ADK). It uses a router-based architecture where a "Root" agent directs traffic to specialized sub-agents.

Here's how they work together:

```text
User 👤
  ↕️ (WebSocket 🔌)
Runner Service 🏃
  ↕️
Root Agent (Router) 🚦
  ├── 📂 Immigration Agent (Assess Case)
  ├── 🏛️ Gov Sources Agent (Google Search)
  ├── ⚖️ Legal Sources Agent (Legal Research)
  └── ✍️ Synthesizer Agent (Final Advice)
```

### Key Features ✨
This project shows off some cool agentic concepts:

1.  **Multi-Agent System 🤖**:
    -   **Root Agent**: The boss! Orchestrates the flow and sends tasks to the right expert.
    -   **Immigration Agent**: The detective. Asks questions to understand your case.
    -   **Authoritative Gov Sources Agent**: The researcher. Uses **Google Search** to find official government info.
    -   **Legal Sources Agent**: The lawyer. Looks up relevant legal precedents and regulations.
    -   **Synthesizer Agent**: The writer. Puts everything together into a clear answer.

2.  **Tools 🧰**:
    -   **Google Search**: Real-time web access to fetch the latest info. 🌐
    -   **State Management**: Keeps everyone on the same page with a custom `update_state` tool. 💾

3.  **Sessions & Memory 🧠**:
    -   Uses `InMemorySessionService` so the agent remembers what you said earlier.
    -   Supports **Long-running operations** for smooth, continuous voice sessions. ⏳

4.  **Observability 🔍**:
    -   We added a sweet logging system with emojis (🤖, ✅) so you can see exactly when an agent starts, finishes, or calls a model. Debugging made easy! 🐛

5.  **Voice Interface 🗣️**:
    -   Engage in real-time, natural voice conversations with the agent, powered by **WebSockets** for low-latency communication. 🎙️

![Running App](docs/running.png)

### Technical Stack 💻
-   **Language**: Python 🐍
-   **AI Model**: Gemini 2.5 Flash (Native Audio Preview) ⚡
-   **Framework**: Google Agent Development Kit (ADK) 🧰
-   **Communication**: WebSockets 🔌
-   **Server**: Uvicorn / FastAPI 🚀

---

## Setup & Usage ⚙️

### Prerequisites
-   Python 3.10+
-   A Google Cloud Project with Gemini API access.

### Installation 📥

1.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd adk-playground
    ```

2.  **Install dependencies**:
    This project uses `uv` for dependency management.
    ```bash
    uv sync
    ```
    Or using pip:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configure Environment**:
    Create a `.env` file in the `src` directory with the following structure:
    ```env
    GOOGLE_GENAI_USE_VERTEXAI=False
    GOOGLE_API_KEY=sdd..
    ```

### Running the Agent ▶️

Start the agent server with this command:

```bash
python -m src.main
```

The server will start on `http://127.0.0.1:8000`. You can interact with the agent through the ADK client or your configured frontend. Happy coding! 🎉

---

## Documentation for Judges 👨‍⚖️👩‍⚖️

-   **Codebase Structure**:
    -   `src/ai/agents`: Where the agent magic happens.
    -   `src/ai/agents/immigration`: The brain of the Immigration Assistant.
    -   `src/ai/tools`: Custom tools for the agents.
    -   `src/ai/runner_service.py`: Runs the show.