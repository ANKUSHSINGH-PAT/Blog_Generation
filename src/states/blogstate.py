from typing import TypedDict, Optional
from pydantic import BaseModel, Field

class Blog(BaseModel):
    title: str = Field(description="Title of the blog")
    content: str = Field(description="Content of the blog")

class BlogState(TypedDict, total=False):
    topic: str
    blog: Blog
    current_language: str
