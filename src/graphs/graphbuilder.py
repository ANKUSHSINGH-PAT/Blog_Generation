from src.states.blogstate import BlogState
from src.nodes.blog_node import BlogNode
from langgraph.graph import StateGraph, START, END

class GraphBuilder:
    def __init__(self, llm):
        self.llm = llm
        self.graph = StateGraph(BlogState)

    # ------------------------
    # Simple topic graph
    # ------------------------
    def build_graph(self):
        self.blog_node_obj = BlogNode(self.llm)

        self.graph.add_node("title_creation", self.blog_node_obj.title_creation)
        self.graph.add_node("content_creation", self.blog_node_obj.content_creation)

        self.graph.add_edge(START, "title_creation")
        self.graph.add_edge("title_creation", "content_creation")
        self.graph.add_edge("content_creation", END)

        return self.graph

    # ------------------------
    # Language translation graph
    # ------------------------
    def build_language_translation_graph(self):
        self.graph = StateGraph(BlogState)
        self.blog_node_obj = BlogNode(self.llm)

        self.graph.add_node("title_creation", self.blog_node_obj.title_creation)
        self.graph.add_node("content_creation", self.blog_node_obj.content_creation)
        self.graph.add_node("route", self.blog_node_obj.route_language_translation)

        # Translation nodes — lowercase names match router
        self.graph.add_node(
            "english",
            lambda state: self.blog_node_obj.language_translation(state, current_language="english")
        )
        self.graph.add_node(
            "hindi",
            lambda state: self.blog_node_obj.language_translation(state, current_language="hindi")
        )
        self.graph.add_node(
            "spanish",
            lambda state: self.blog_node_obj.language_translation(state, current_language="spanish")
        )

        # Graph edges
        self.graph.add_edge(START, "title_creation")
        self.graph.add_edge("title_creation", "content_creation")
        self.graph.add_edge("content_creation", "route")

        self.graph.add_conditional_edges(
            "route",
            self.blog_node_obj.route_decision,
            {
                "english": "english",
                "hindi": "hindi",
                "spanish": "spanish"
            }
        )

        self.graph.add_edge("english", END)
        self.graph.add_edge("hindi", END)
        self.graph.add_edge("spanish", END)

        return self.graph

    # ------------------------
    # Setup graph based on usecase
    # ------------------------
    def setup_graph(self, usecase: str):
        if usecase == "topic":
            return self.build_graph()
        elif usecase == "language_translation":
            return self.build_language_translation_graph()
        return self.graph
