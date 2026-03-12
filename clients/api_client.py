import requests
import logging
import time

from utils.config import BASE_URL


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)


class APIClient:

    RETRIES = 3
    TIMEOUT = 5


    @staticmethod
    def get(endpoint):

        url = f"{BASE_URL}{endpoint}"

        for attempt in range(APIClient.RETRIES):

            try:

                logging.info(f"GET {url} | Attempt {attempt+1}")

                response = requests.get(url, timeout=APIClient.TIMEOUT)

                logging.info(f"Status Code: {response.status_code}")

                return response

            except requests.exceptions.RequestException as e:

                logging.warning(f"Request failed: {e}")

                if attempt < APIClient.RETRIES - 1:

                    time.sleep(1)

                else:

                    raise


    @staticmethod
    def post(endpoint, payload):

        url = f"{BASE_URL}{endpoint}"

        for attempt in range(APIClient.RETRIES):

            try:

                logging.info(f"POST {url} | Attempt {attempt+1}")
                logging.info(f"Payload: {payload}")

                response = requests.post(
                    url,
                    json=payload,
                    timeout=APIClient.TIMEOUT
                )

                logging.info(f"Status Code: {response.status_code}")

                return response

            except requests.exceptions.RequestException as e:

                logging.warning(f"Request failed: {e}")

                if attempt < APIClient.RETRIES - 1:

                    time.sleep(1)

                else:

                    raise