# Model Context Protocol (MCP) - Groq & Docker Implementation

This repository contains my completed implementation of the Model Context Protocol (MCP) architecture. I have significantly modified the original course structure to bypass paid OpenAI dependencies, opting instead for a fully free, high-speed open-source integration using Groq, and containerized the final server environment using Docker.

## 🚀 Key Engineering Modifications

* **Groq API Integration:** Swapped the standard OpenAI API dependencies for Groq's lightning-fast cloud engine.
* **Open-Source Tool Calling:** Configured the application to utilize Meta's `llama-3.3-70b-versatile` model for highly accurate, free function/tool calling.
* **Environment Variables:** Refactored client scripts to dynamically pull custom API keys and transport methods (SSE vs. Stdio) from secure `.env` files.
* **Docker Containerization:** Packaged the local Python MCP server into a standardized Docker container, mapping local port 8050 to allow seamless external client connections.

## 📂 Repository Structure

* **`3-simple-server-setup/`**: A foundational local MCP server utilizing standard input/output (`stdio`) to host a functional calculator tool.
* **`4-openai-integration/`**: The modified client application that connects Groq's Llama 3.3 model to a local Python server, allowing the LLM to read local JSON databases.
* **`5-mcp-vs-function-calling/`**: A comparative script demonstrating traditional, manual LLM function-calling vs. the streamlined MCP approach.
* **`6-run-with-docker/`**: The complete, containerized production environment. Includes the `Dockerfile` and SSE transport configurations.

## 🛠️ How to Run Locally

### 1. Environment Setup
Create a `.env` file in the root directory and add your free Groq API key:
\`\`\`text
GROQ_API_KEY=your_api_key_here
TRANSPORT=stdio
\`\`\`

### 2. Install Dependencies
Ensure you have Python 3.11+ installed, then run:
\`\`\`bash
pip install -r requirements.txt
\`\`\`

### 3. Running the Dockerized Server (Chapter 6)
Ensure Docker Desktop is running on your machine, then execute:
\`\`\`bash
# Build the container
docker build -t mcp-server .

# Run the container on port 8050
docker run -p 8050:8050 mcp-server
\`\`\`

Once the server is live, run `python client.py` in a separate terminal to test the AI's ability to call the containerized tools.
