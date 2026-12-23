import json
import urllib.request          # built into Python, for web requests

url = "https://jsonplaceholder.typicode.com/todos/1"
response = urllib.request.urlopen(url, timeout=10)   # send it, wait up to 10s
data = json.loads(response.read())                   # JSON to dictionary
print(f"title: {data["title"]}")
print(f"done: {data["completed"]}")
