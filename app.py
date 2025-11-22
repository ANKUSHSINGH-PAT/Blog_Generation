import os
from dotenv import load_dotenv
from fastapi import Request
load_dotenv()
from fastapi import FastAPI
from src.llms.groqllm import GroqLLM
from src.graphs.graphbuilder import GrapaBuilder

app=FastAPI()

os.environ["LANGCHAIN_API_KEY"]=os.getenv("LANGCHAIN_API_KEY")

@app.post("/blogs")
async def create_blog(request:Request):
    data=await request.json()
    topic=data.get("topic","")

    groq_llm_obj=GroqLLM()
    llm=groq_llm_obj.get_llm()

    graph_builder=GrapaBuilder(llm)
    if data:
        graph=graph_builder.setup_graph(usecase="topic")
        app_graph=graph.compile()
        state=app_graph.invoke({"topic":topic})

    return {"data":state}

if __name__=="__main__":
    import uvicorn
    uvicorn.run("app:app",host="0.0.0.0",port=8000,reload=True)

