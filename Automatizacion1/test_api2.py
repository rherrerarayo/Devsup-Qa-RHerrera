import requests

def test_get_products():
    url = "https://api.demoblaze.com/entries"
    response = requests.get(url)

    assert response.status_code == 200
    data = response.json()
    assert "Items" in data
    assert len(data["items"]) > 0