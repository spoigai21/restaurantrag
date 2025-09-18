# Restaurant RAG  

## Project Overview

The **Restaurant RAG Chatbot** can answer questions about personally recommended restaurants (includes cuisine type and location) by searching a **ChromaDB database** that stores restaurant data.  

- Uses **Ollama** to generate vector embeddings of user queries.
- Retrieves the closest matches from ChromaDB.
- Exposes the query tool as an **MCP server** via **FastMCP**.
- Front end is handled by **Open WebUI**, which connects to the MCP server and enables LLM usage through Ollama server  

Make sure to use **Python 3.11** to run this on your local computer.  

---

## Set Up Instructions
> These setup instructions are written for **macOS**.  
> If you are on Linux or Windows, please adjust commands accordingly.

### 1. Create the Virtual Environment
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install chromadb ollama fastmcp
```

### 2. Install Ollama LLM and Embedding Models
```bash
brew install ollama
ollama pull mxbai-embed-large
ollama pull gemma3:4b
```

### 3. Create and Load the Database

```bash
# Create DB schema
python src/db_setup.py  

# Load sample data
python src/db_loader.py
```


### 4. Run the MCP tool server
`python src/restaurant_tool.py`  

### 5. Set Up OpenWebUI
Docker is preferred set up method  

**The exact setup instructions can be found here ->** https://github.com/open-webui/open-webui/blob/main/README.md

### 6. Connect everything together
1. **Start ollama server** (so OpenWebUI can then use to access it):
```bash
ollama serve
```
2. **Start MCP server**
```bash
mcpo --host 0.0.0.0 --port 8001 -- python3 restaurantTool/restaurant_tool.py
```

3. **Start OpenWebUI via Docker**  
After OpenWebUI is running:  

    1. Click your profile icon in the **bottom-left** corner.  
    2. Go to **Settings → Tools**.  
    3. Click the **➕ (Add Tool)** button in the top-right.  
    4. Enter the MCP server URL: http://localhost:8001
    5. Save and confirm the tool is connected
---

**Example**

![Example](docs/exampleRAG.png)



