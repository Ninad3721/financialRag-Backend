from typing import Any, Dict, List, Optional
from pydantic import BaseModel
class apiResponse(BaseModel):
    body : List[Dict] | Any
    status: int
    message : str
