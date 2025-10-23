from typing import Any, Optional, Union
from pydantic import BaseModel

class Developer(BaseModel):
    name: str
    experience: Optional[int] = None

class Project(BaseModel):
    title: str
    description: Optional[str] = None
    languages: Optional[list[str]] = []
    lead_developer: Developer