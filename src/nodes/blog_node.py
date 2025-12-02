from src.states.blogstate import BlogState,Blog
from langchain_core.messages import HumanMessage

class BlogNode:
    """A node representing a blog post in a content management system."""

    def __init__(self, llm):
        self.llm = llm

    # ------------------------
    # Generate blog title
    # ------------------------
    def title_creation(self, state: BlogState) -> dict:
        if state.get("topic"):
            prompt = (
                "You are an expert blog title generator. "
                "Create a catchy and relevant blog title for the topic: '{topic}'. "
                "The title should be friendly for readers."
            )
            system_message = prompt.format(topic=state["topic"])
            response = self.llm.invoke(system_message)

            return {
                "blog": {
                    "title": response.content
                }
            }

    # ------------------------
    # Generate blog content
    # ------------------------
    def content_creation(self, state: BlogState) -> dict:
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

    # ------------------------
    # Language translation
    # ------------------------
    def language_translation(self, state: BlogState, current_language: str = None) -> dict:
        if current_language is None:
            current_language = state.get("current_language", "english")

        # Extract original blog content
        blog_content = state["blog"]["content"]

        prompt = f"""
    Translate the following blog content into {current_language}.

    - Maintain the original meaning and tone.
    - Provide a fluent and natural translation.
    - Add appropriate cultural references for {current_language}.
    - **Output MUST be a valid JSON with exactly these two keys:**
    "title": translated blog title
    "content": translated blog content

    Original blog content:
    {blog_content}

    Example output:
    {{
    "title": "...translated title...",
    "content": "...translated content..."
    }}
    """

        # Invoke LLM with structured output
        translated_blog: Blog = self.llm.with_structured_output(Blog).invoke(prompt)

        return {
            "blog": {
                "title": translated_blog.title,
                "content": translated_blog.content
            },
            "current_language": current_language
        }

        # ------------------------
        # Dummy router node (must return dict)
    # ------------------------
    def route_language_translation(self, state: BlogState) -> BlogState:
        # Simply return state; conditional routing uses route_decision
        return state

    # ------------------------
    # Route decision for conditional edges
    # ------------------------
    def route_decision(self, state: BlogState) -> str:
        lang = state.get("current_language", "english").lower()
        if lang == "hindi":
            return "hindi"
        elif lang == "spanish":
            return "spanish"
        else:
            return "english"
