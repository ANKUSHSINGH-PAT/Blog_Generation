from typing import TypedDict, Optional

class Blog(TypedDict):
    title: str
    content: str

class BlogState(TypedDict, total=False):
    topic: str
    blog: Blog
    current_language: str
