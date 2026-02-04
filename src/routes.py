from typing import List
from fastapi import APIRouter, status
from src.service import Service


ROUTER = APIRouter(prefix='/api')


@ROUTER.get('/')
async def root():
  return { 'message': 'Hello World!' }


@ROUTER.get('/get-telemetry', status_code=status.HTTP_200_OK)
async def get_telemetry(deviceList : List[str] = None):
  if not deviceList:
    deviceList = []
    # GENERATE 500 SNs
    for i in range(500):
      deviceList.append(f'SN-{i}')
  response, errors = await Service().get_telemetry(deviceList)
  return {
    'statusCode' : status.HTTP_200_OK,
    'success' : response,
    'failures' : errors,
  }
