import requests

CLIENT = {
    "lead_source": "organic_search",
    "industry": "technology",
    "employment_status": "employed",
    "location": "europe",
    "number_of_courses_viewed": 4,
    "annual_income": 80304.0,
    "interaction_count": 7,
    "lead_score": 0.74,
}

# 1. Add the http:// scheme
# 2. Use 'localhost' or '127.0.0.1' when sending requests to a local server
url = "http://localhost:9696/predict"

# 3. Pass CLIENT via the json keyword argument
res = requests.post(url, json=CLIENT)

# Check the output
print(res.status_code)
print(res.json())

print(round(res.json()['conversion_probability'], 4))