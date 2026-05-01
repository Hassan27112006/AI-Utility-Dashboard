import requests
from requests.adapters import HTTPAdapter, Retry


class BaseService:
    def __init__(self):
        self.session = requests.Session()
        retries = Retry(
            total=2,
            backoff_factor=0.5,
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["GET"],
        )
        adapter = HTTPAdapter(max_retries=retries)
        self.session.mount("https://", adapter)
        self.session.mount("http://", adapter)

    def fetch(self, url, params=None):
        try:
            response = self.session.get(url, params=params, timeout=12)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as exc:
            return {"error": "Unable to fetch data from the API.", "details": str(exc)}
        except ValueError:
            return {"error": "Unexpected response format from remote API."}
