"""Domain entities for ModelBench.

Model classes representing core domain concepts.
"""

from typing import Optional
from pydantic import BaseModel, Field

class Model(BaseModel):
    """Represents a machine learning model within the ModelBench system.

    Attributes:
        id: Unique identifier for the model.
        name: Human-readable name of the model.
        version: Semantic version of the model.
        description: Optional description of the model's purpose.
        author: Optional identifier of the model's creator.
        created_at: Timestamp when the model was registered.
        is_active: Flag indicating if the model is currently active.
    """

    id: str = Field(..., description="Unique identifier for the model")
    name: str = Field(..., description="Human-readable name of the model")
    version: str = Field(..., description="Semantic version of the model")
    description: Optional[str] = Field(None, description="Optional description of the model's purpose")
    author: Optional[str] = Field(None, description="Identifier of the model's creator")
    created_at: str = Field(..., description="Timestamp when the model was registered")
    is_active: bool = Field(..., description="Flag indicating if the model is currently active")

    model_config = {"json_schema_extra": {"examples": [{"id": "model_001", "name": "DemoModel", "version": "1.0.0", "description": "A demonstration model", "author": "dev", "created_at": "2023-01-01T00:00:00Z", "is_active": True}]}}