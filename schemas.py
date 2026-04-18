from pydantic import BaseModel, Field

class WeatherResponse(BaseModel):
    city: str
    temperature: float
    description: str = Field(..., json_schema_extra={"example": "clear sky"})

class ErrorResponse(BaseModel):
    detail: str