import requests

SERVER_URL = "http://127.0.0.1:8000/alerts"

try:
    files = [
        ("files", open("test1.py", "rb")),
        ("files", open("test2.py", "rb"))
    ]

    print("שולח קבצים לשרת...")

    response = requests.post(
        SERVER_URL,
        files=files
    )

    print("\nסטטוס:")
    print(response.status_code)

    print("\nתגובת השרת:")
    print(response.json())

except Exception as e:
    print(f"שגיאה: {e}")

finally:
    # סוגרים קבצים
    for _, file in files:
        file.close()