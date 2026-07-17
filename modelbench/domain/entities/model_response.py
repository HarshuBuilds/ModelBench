"""Domain entity for model responses."""

from typing import Optional
from pydantic import BaseModel, Field


class ModelResponse(BaseModel):
    """Represents a response from a language model.
    
    Attributes:
        text: The generated text response from the model.
        tokens_used: Optional count of tokens used in generation.
        latency_ms: Optional latency in milliseconds for the request.
    """
    
    text: str = Field(..., description="The generated text response from the model")
    tokens_used: Optional[int] = Field(None, description="Number of tokens used in generation")
    latency_ms: Optional[float] = Field(None, description="Latency in milliseconds for the request")
