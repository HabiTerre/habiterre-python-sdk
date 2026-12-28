"""Response models. Unknown keys are ignored so new server fields never break existing clients."""

from pydantic import BaseModel, ConfigDict


class _ResponseModel(BaseModel):
    model_config = ConfigDict(extra="ignore", frozen=True)


class SubmittedField(_ResponseModel):
    """One field on a submitted order. Match it by the user_fid you sent."""

    user_fid: str | None = None
    grower_id: str | None = None
    year_of_practice_change: int | None = None


class SubmittedOrder(_ResponseModel):
    order_id: str
    project_id: str
    status: str
    name: str | None = None
    crs: str | None = None
    fields: list[SubmittedField] = []
