"""Domain entities for ModelBench.

Prompt classes representing core domain concepts.
"""

from typing import Optional
from pydantic import BaseModel, Field

class Prompt(BaseModel):
    """Represents a prompt template or instruction within the ModelBench system.

    Attributes:
        id: Unique identifier for the prompt.
        name: Human-readable name of the prompt.
        description: Optional description of the prompt's purpose.
        content: The actual prompt text.
        author: Optional identifier of the prompt's creator.
        created_at: Timestamp when the prompt was registered.
        is_active: Flag indicating if the prompt is currently active.
    """

    id: str = Field(..., description="Unique identifier for the prompt")
    name: str = Field(..., description="Human-readable name of the prompt")
    description: Optional[str] = Field(None, description="Optional description of the prompt's purpose")
    content: str = Field(..., description="The actual prompt text")
    author: Optional[str] = Field(None, description="Identifier of the prompt's creator")
    created_at: str = Field(..., description="Timestamp when the prompt was registered")
    is_active: bool = Field(..., description="Flag indicating if the prompt is currently active")

    model_config = {"json_schema_extra": {"examples": [{"id": "prompt_001", "name": "GreetingPrompt", "description": "A greeting prompt", "content": "Hello {name}!", "author": "dev", "created_at": "2023-01-01T00:00:00Z", "is_active": True}]}}