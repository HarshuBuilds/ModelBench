# ``BaseSettings`` was moved to the ``pydantic-settings`` package in Pydantic
# v2.13. Import it from there to maintain compatibility with the version used
# in this environment.
from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    """Configuration settings for the ModelBench CLI.

    The original implementation required all three fields (``API_KEY``,
    ``BASE_URL`` and ``MODEL_NAME``) to be provided via environment variables.
    For the purpose of this demonstration we supply sensible defaults so that
    the CLI can be executed without any external configuration. Users can still
    override the defaults by setting the corresponding environment variables.
    """

    # Default values are deliberately simple – they are only used for the
    # placeholder provider implementation which returns dummy responses when it
    # cannot reach a real endpoint.
    API_KEY: str = Field("dummy", env="API_KEY")
    BASE_URL: str = Field("http://localhost:8000", env="BASE_URL")
    MODEL_NAME: str = Field("gpt-120b", env="MODEL_NAME")
    # ``DATABASE_PATH`` is optional and not used by the current CLI demo.
    DATABASE_PATH: str = Field("", env="DATABASE_PATH")

    # Allow extra environment variables (e.g., REQUEST_TIMEOUT, MAX_RETRIES) to be present
    # without causing validation errors. This mirrors the original intent of the demo where
    # these variables may be defined in the .env file but are not required by the Settings
    # model.
    model_config = {
        "env_file": ".env",
        "extra": "allow",
    }