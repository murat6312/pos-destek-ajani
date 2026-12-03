"""Sahte Terminal Yönetim API'si için HTTP adaptörü."""

from datetime import date

import httpx

from .base import TmsError


class HttpTmsAdapter:
    def __init__(self, base_url: str | None = None, *, client: httpx.Client | None = None, timeout: float = 10.0):
        # Testler, sunucu ayağa kaldırmadan uygulamaya bağlı bir istemci verebilir.
        self._client = client or httpx.Client(base_url=base_url, timeout=timeout)

    def _request(self, method: str, path: str, **kwargs):
        try:
            response = self._client.request(method, path, **kwargs)
        except httpx.HTTPError as exc:
            raise TmsError(503, f"Terminal yönetim sistemine ulaşılamadı ({type(exc).__name__})") from exc
        if response.status_code >= 400:
            try:
                detail = response.json().get("detail")
            except ValueError:
                detail = response.text
            raise TmsError(response.status_code, detail)
        return response.json()

    def get_merchant(self, merchant_id: str) -> dict:
        return self._request("GET", f"/merchants/{merchant_id}")

    def list_terminals(self, merchant_id: str) -> list[dict]:
        return self._request("GET", f"/merchants/{merchant_id}/terminals")

    def get_terminal_status(self, terminal_id: str) -> dict:
        return self._request("GET", f"/terminals/{terminal_id}/status")

    def list_transactions(self, merchant_id: str, on: date, terminal_id: str | None = None) -> list[dict]:
        params = {"date": on.isoformat()}
        if terminal_id:
            params["terminal_id"] = terminal_id
        return self._request("GET", f"/merchants/{merchant_id}/transactions", params=params)

    def get_transaction(self, transaction_id: str) -> dict:
        return self._request("GET", f"/transactions/{transaction_id}")

    def list_settlements(self, merchant_id: str, date_from: date, date_to: date) -> list[dict]:
        params = {"date_from": date_from.isoformat(), "date_to": date_to.isoformat()}
        return self._request("GET", f"/merchants/{merchant_id}/settlements", params=params)

    def create_ticket(
        self, merchant_id: str, *, category: str, summary: str, priority: str, terminal_id: str | None
    ) -> dict:
        body = {
            "merchant_id": merchant_id,
            "terminal_id": terminal_id,
            "category": category,
            "summary": summary,
            "priority": priority,
        }
        return self._request("POST", "/tickets", json=body)

    def create_refund_request(
        self, merchant_id: str, *, transaction_id: str, amount_kurus: int, reason: str
    ) -> dict:
        body = {
            "merchant_id": merchant_id,
            "transaction_id": transaction_id,
            "amount_kurus": amount_kurus,
            "reason": reason,
        }
        return self._request("POST", "/refund-requests", json=body)

    def get_refund_request(self, request_id: str) -> dict:
        return self._request("GET", f"/refund-requests/{request_id}")
