from src.states.blogstate import BlogState

class BlogNode:
    """A node representing a blog post in a content management system."""
    
    def __init__(self, llm):
        self.llm = llm
    
    def title_creation(self, state: BlogState) -> dict:
        """Generates a blog title based on the topic."""
        
        if state.get("topic"):
            prompt = (
                "You are an expert blog title generator. "
                "Create a catchy and relevant blog title for the topic: '{topic}'. "
                "The title should be friendly for readers."
            )
            
            system_message = prompt.format(topic=state["topic"])
            response = self.llm.invoke(system_message)

            # Update blog state
            return {
                "blog": {
                    "title": response.content
                }
            }

    def content_creation(self, state: BlogState) -> dict:
        """Generates blog content based on the title and topic."""
        
        if state.get("blog") and state["blog"].get("title"):
            prompt = (
                "You are an expert blog content writer. "
                "Write a detailed and engaging blog post based on the title: '{title}'. "
                "The content should be informative and well-structured."
            )

            system_message = prompt.format(title=state["blog"]["title"])
            response = self.llm.invoke(system_message)

            return {
                "blog": {
                    "title": state["blog"]["title"],
                    "content": response.content
                }
            }
