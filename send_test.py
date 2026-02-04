import requests

# Use 5001 to match the change above
url = 'http://127.0.0.1:5001/parse'
image_path = r'C:\Users\pprat\Desktop\Ger_Doc\PASSPORT_PATGIRI.jpeg.jpg'

with open(image_path, 'rb') as f:
    files = {'file': f}
    print("Sending request...")
    try:
        r = requests.post(url, files=files)
        print("Status:", r.status_code)
        print("Response:", r.text)
    except Exception as e:
        print("Could not connect:", e)