from pydantic import BaseModel, ConfigDict


class HabiTerreModel(BaseModel):
    """Base for all generated API models: unknown keys are rejected and instances are immutable."""

    model_config = ConfigDict(extra="forbid", frozen=True, populate_by_name=True)
