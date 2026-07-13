from pydantic import BaseModel
from typing import Optional, Any

class BaseResponse(BaseModel):
    statusCode: int
    error: Optional[str] = None
    message: str
    data: Optional[Any] = None

def create_response(
    statusCode: int,
    message: str,
    data: Any = None,
    error: str = None
):
    return BaseResponse(
        statusCode=statusCode,
        message=message,
        error=error,
        data=data
    )
