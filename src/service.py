from typing import List
import httpx
import hashlib
import time
import asyncio


class Service():
  def __init__(self):
    # DETAILS HARDCODED FOR EASY SIMULATION
    self.apiUrl = 'http://localhost:3000/device/real/query'
    self.apiClient = httpx.AsyncClient()
    self.secretKey = 'e07de5378aa4d1f006bca38b'

  def create_signature(self, timestamp : str = None):
    if not timestamp:
      timestamp = str(int(time.time()))
    payload = f'/device/real/query{self.secretKey}{timestamp}'
    return hashlib.md5(payload.encode('utf-8')).hexdigest()

  async def get_telemetry(self, deviceList : List[str]):
    try:
      finalResponse = []
      errors = []
      n = len(deviceList)

      for i in range(0, n, 10):
        timestamp = str(int(time.time()))
        signature = self.create_signature(timestamp)
        headers = {
          'Signature': signature,
          'Timestamp': timestamp,
          'Content-Type': 'application/json',
        }

        # SPLIT LIST INTO BATCHES
        end = min(i + 10, n)
        batch = deviceList[i:end]
        body = {
          'sn_list' : batch,
        }

        for attempt in range(2):
          try:
            response = await self.apiClient.post(
              self.apiUrl,
              json=body,
              headers=headers
            )

            response.raise_for_status()
            response = response.json()

            finalResponse.extend(response.get('data', []))
          except httpx.HTTPStatusError as e:
            # RETRY LOGIC
            if attempt == 0 and e.response.status_code in (429, 500, 502, 503, 504):
              await asyncio.sleep(2)
              continue
            body = e.response.json()
            message = body.get('error', body)

            errors.append({
              'batch' : batch,
              'status_code': e.response.status_code,
              'message': message,
            })
          break
        await asyncio.sleep(1)

    except Exception as e:
      errors.append({
        'batch' : batch,
        'exception': str(e),
      })

    return finalResponse, errors
