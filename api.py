from fastapi import APIRouter, HTTPException
from schemas import WeatherResponse
from services import weather_service

router = APIRouter(prefix="/v1/weather", tags=["weather"])

# Простой маппинг для примера
CITY_MAP = {
    (55.75, 37.61): "Moscow",
    (59.93, 30.36): "Saint Petersburg",
    (52.52, 13.41): "Berlin"
}

@router.get("/current", response_model=WeatherResponse)
async def get_current_weather(lat: float, lon: float):
    try:
        data = await weather_service.get_weather(lat, lon)
        
        city_name = CITY_MAP.get((lat, lon), f"Unknown City ({lat}, {lon})")
        
        return {
            "city": city_name,
            "temperature": data["temperature"],
            "description": "Weather data from Open-Meteo"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))