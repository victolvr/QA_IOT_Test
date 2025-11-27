# Scenario 1: Get last feed
def test_get_last_feed(base_url, get_request, logger):
    logger.info("Test: GET last feed")

    url = f"{base_url}/feeds/last.json"
    response = get_request(url)

    assert response.status_code == 200
    data = response.json()

    assert "created_at" in data
    assert "entry_id" in data
    assert any(key.startswith("field") for key in data.keys())

# Scenario 2: Get all feeds with limit
def test_get_all_feeds_limit(base_url, get_request, logger):
    logger.info("Test: GET feeds with limit=5")

    url = f"{base_url}/feeds.json"
    params = {"results": 5}

    response = get_request(url, params=params)
    assert response.status_code == 200

    data = response.json()

    assert "feeds" in data
    assert len(data["feeds"]) <= 5

# Scenario 3: Get field 1
def test_get_field_1(base_url, get_request, logger):
    logger.info("Test: GET field 1")

    url = f"{base_url}/fields/1.json"
    response = get_request(url)

    assert response.status_code == 200

    data = response.json()
    assert "channel" in data
    assert "feeds" in data

# Scenario 4: Get channel info
def test_channel_info(base_url, get_request, logger):
    logger.info("Test: GET channel info")

    url = f"{base_url}.json"
    response = get_request(url)

    assert response.status_code == 200

    data = response.json()

    # valida estrutura real da API
    assert "id" in data
    assert data["id"] == 3096127
    assert "name" in data
    assert "created_at" in data

# Scenario 5: Get results with invalid limit
def test_results_with_invalid_limit(base_url, get_request, logger):
    logger.info("Test: GET feeds with invalid limit")

    url = f"{base_url}/feeds.json"
    params = {"results": "invalid"}

    response = get_request(url, params=params)

    assert response.status_code == 200

    data = response.json()
    assert "feeds" in data
