import os
import uvicorn
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import re

# Load environment variables
load_dotenv()

from src.llms.groqllm import GroqLLM
from src.graphs.graphbuilder import GraphBuilder

app = FastAPI()

# Set LangChain API key
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")


# ------------------------------
# Pydantic request model
# ------------------------------
class BlogRequest(BaseModel):
    topic: str
    language: str = "hindi"  # default language


# ------------------------------
# API: Create Blog
# ------------------------------
@app.post("/blogs")
async def create_blog(payload: BlogRequest):
    topic = payload.topic.strip()
    language = payload.language.strip().lower()

    if not topic:
        raise HTTPException(status_code=400, detail="Topic cannot be empty")

    print("Topic received:", topic)
    print("Target language:", language)

    # ---------------------
    # 1. LLM Initialization
    # ---------------------
    print("STEP 1: Initializing LLM...")
    try:
        groq_llm_obj = GroqLLM()
        llm = groq_llm_obj.get_llm()
        print("STEP 1: LLM initialized.")
    except Exception as e:
        print("LLM ERROR:", e)
        raise HTTPException(status_code=500, detail=f"LLM initialization failed: {str(e)}")

    # ---------------------
    # 2. Build Graph
    # ---------------------
    print("STEP 2: Building graph...")
    try:
        graph_builder = GraphBuilder(llm)
        graph = graph_builder.setup_graph(usecase="language_translation")
        app_graph = graph.compile()  # already returns StateGraph
        print("STEP 2: Graph build successful.")
    except Exception as e:
        print("GRAPH ERROR:", e)
        raise HTTPException(status_code=500, detail=f"Graph build failed: {str(e)}")

    # ---------------------
    # 3. Execute Graph
    # ---------------------
    print("STEP 3: Executing graph...")
    try:
        initial_state = {
            "topic": topic,
            "blog": {"title": "", "content": ""},
            "current_language": language
        }
        state = app_graph.invoke(initial_state)
        print("STEP 3: Graph execution complete.")

        raw_title = state["blog"].get("title", "")
        raw_content = state["blog"].get("content", "")

        # -------------------------
        # CLEAN TITLE AND CONTENT
        # -------------------------
        match = re.search(r"\*\*(.*?)\*\*", raw_title)
        clean_title = match.group(1).strip() if match else raw_title.strip()

        clean_content = re.sub(r"\*\*(.*?)\*\*", r"\1", raw_content)
        clean_content = re.sub(r"#+\s*", "", clean_content)
        clean_content = re.sub(r"^\d+\.\s*", "", clean_content, flags=re.MULTILINE)
        clean_content = clean_content.strip()

        return {
            "title": clean_title,
            "content": clean_content,
            "language": language
        }

    except Exception as e:
        print("GRAPH EXECUTION ERROR:", e)
        raise HTTPException(status_code=500, detail=f"Graph execution failed: {str(e)}")


# ------------------------------
# Main entry (local run)
# ------------------------------
if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
