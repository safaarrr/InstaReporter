
import requests

url = "https://www.facebook.com/"

try:
    response = requests.get(
        url,
        timeout=15,
        allow_redirects=True
    )

    print("Status:", response.status_code)
    print("Final URL:", response.url)
    print("Redirects:", len(response.history))
    print("Content-Type:",
          response.headers.get("Content-Type"))
    print("Response length:", len(response.text))

    marker = '["_js_datr","'

    print("Expected marker found:",
          marker in response.text)

    print("Response preview:")
    print(response.text[:500])

except requests.RequestException as error:
    print("Request failed:", error)
