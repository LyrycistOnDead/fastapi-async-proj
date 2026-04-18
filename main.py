from contextlib import asynccontextmanager
from fastapi import FastAPI
import uvicorn
from api import router as weather_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    print('Starting up...')
    yield
    print('Shutting down...')

app = FastAPI(
    title='Async Clean API',
    description='Пример асинхронного микросервиса с запросом погоды'
)

app.include_router(weather_router)

@app.get('/healthcheck')
async def healthcheck():
    return {'status': 'OK', 'version': '1.0.0'}

if __name__ == '__main__':
    uvicorn.run('main:app', host='0.0.0.0', port=8000, reload=True) 