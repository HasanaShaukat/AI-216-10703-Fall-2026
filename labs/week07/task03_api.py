import requests
from common import DATA, OUT, read_json, write_json

url = "https://api.github.com/repos/python/cpython"
mode, reference = "live_api", url
try:
    response = requests.get(url, timeout=10)
    print("HTTP:", response.status_code, "URL:", response.url)
    response.raise_for_status()
    data = response.json()
    if not isinstance(data, dict):
        raise ValueError("API JSON must be a dictionary")
except (requests.RequestException, ValueError) as exc:
    print("Live request unavailable/invalid:", exc)
    mode, reference = "offline_fixture", "data/api_repository_fixture.json"
    data = read_json(DATA / "api_repository_fixture.json")
if not isinstance(data, dict):
    raise ValueError("Repository data must be a dictionary")
required = {"full_name": str, "language": (str, type(None)),
            "stargazers_count": int, "forks_count": int}
for key, typ in required.items():
    if key not in data or not isinstance(data[key], typ):
        raise ValueError(f"Missing or invalid API field: {key}")
write_json(OUT / "api_summary.json", {
    "source_mode": mode, "source_reference": reference,
    "repository_name": data["full_name"], "language": data["language"],
    "stars": data["stargazers_count"], "forks": data["forks_count"]
})
print("Saved API summary; mode:", mode)
