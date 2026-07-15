import requests


API_URL = "http://127.0.0.1:8000/predict"


def predict_via_api(data):

    try:

        response = requests.post(
            API_URL,
            json=data,
            timeout=10
        )

        return response.json()


    except Exception as e:

        return {
            "error": str(e)
        }