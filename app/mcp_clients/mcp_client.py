# app/utils/mcp_client.py

import httpx


class MCPClient:

    def __init__(self, base_url: str, timeout: int = 60):

        self.base_url = base_url.rstrip("/")

        self.client = httpx.AsyncClient(timeout=timeout)

    # ====================================
    # GENERIC REQUEST
    # ====================================

    async def request(
        self, method: str, endpoint: str, payload: dict = None, params: dict = None
    ):

        response = await self.client.request(
            method=method,
            url=f"{self.base_url}/{endpoint.lstrip('/')}",
            json=payload,
            params=params,
        )

        response.raise_for_status()

        return response.json()

    # ====================================
    # GET
    # ====================================

    async def get(self, endpoint: str, params: dict = None):

        return await self.request(method="GET", endpoint=endpoint, params=params)

    # ====================================
    # POST
    # ====================================

    async def post(self, endpoint: str, payload: dict = None):

        return await self.request(method="POST", endpoint=endpoint, payload=payload)

    # ====================================
    # PUT
    # ====================================

    async def put(self, endpoint: str, payload: dict = None):

        return await self.request(method="PUT", endpoint=endpoint, payload=payload)

    # ====================================
    # PATCH
    # ====================================

    async def patch(self, endpoint: str, payload: dict = None):

        return await self.request(method="PATCH", endpoint=endpoint, payload=payload)

    # ====================================
    # DELETE
    # ====================================

    async def delete(self, endpoint: str, payload: dict = None):

        return await self.request(method="DELETE", endpoint=endpoint, payload=payload)

    # ====================================
    # CLOSE CLIENT
    # ====================================

    async def close(self):

        await self.client.aclose()
