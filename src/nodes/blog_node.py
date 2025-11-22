from src.states.blogstate import BlogState

class BlogNode:
    """A node representing a blog post in a content management system."""
    def __init__(self,llm):
        self.llm = llm
    
    def title_creation(self,state:BlogState)-> str:
        """Generates a blog title based on the topic and language."""
        if "topic" in state and state["topic"]:
            prompt="You are an expert blog title generator. Create a catchy and relevant blog title for the topic:'{topic}.This title should be friendly for readers"
            system_message=prompt.format(topic=state["topic"])
            response=self.llm.invoke(system_message)
            return {"blog": {"title": response.content}}
        

    def content_creation(self,state:BlogState)-> str:
        """Generates blog content based on the title and language."""
        if "topic" in state and state["topic"]:
            prompt="You are an expert blog content writer. Write a detailed and engaging blog post based on the title:'{topic}'.The content should be informative and well-structured."
            system_message=prompt.format(title=state["blog"]["title"])
            response=self.llm.invoke(system_message)
            return {"blog": {"title":state["blog"]["title"],"content": response.content}}