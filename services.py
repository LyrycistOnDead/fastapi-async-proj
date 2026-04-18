import httpx

class WeatherService:
    def __init__(self):
        self.base_url = 'https://api.open-meteo.com/v1/forecast'

    async def get_weather(self, lat: float, lon: float) -> dict:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                self.base_url,
                params={'latitude': lat, 'longitude': lon, 'current_weather': True}
            )
            response.raise_for_status()
            data = response.json()
            return data['current_weather']
        
weather_service = WeatherService()
