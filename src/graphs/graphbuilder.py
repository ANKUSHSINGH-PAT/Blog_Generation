from src.llms.groqllm import GroqLLM
from langgraph.graph import StateGraph, START, END
from src.states.blogstate import BlogState
from src.nodes.blog_node import BlogNode

class GrapaBuilder:
    def __init__(self,llm):
        self.llm = llm
        self.graph=StateGraph(BlogState)

    def build_graph(self):
        self.blog_node_obj=BlogNode(self.llm)

        self.graph.add_node("title_creation",self.blog_node_obj.title_creation)
        self.graph.add_node("content_creation",self.blog_node_obj.content_creation)

        self.graph.add_edge(START,"title_creation")
        self.graph.add_edge("title_creation","content_creation")
        self.graph.add_edge("content_creation",END)
        return self.graph
    def setup_graph(self,usecase:str):
        if usecase=="topic":
            return self.build_graph()
        return self.graph.compile()

