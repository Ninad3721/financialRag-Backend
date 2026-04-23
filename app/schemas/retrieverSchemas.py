from pydantic import BaseModel
from typing import Literal

class routingResponse(BaseModel):
    route : Literal["financial", "news" , "hybrid"]