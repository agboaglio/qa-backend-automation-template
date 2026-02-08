import pytest


@pytest.mark.api
def test_api_smoke_get(settings, api):
    r = api.get_smoke()

    assert r.status_code == 200, f"Unexpected status={r.status_code}, body={r.text[:200]}"

    ctype = (r.headers.get("Content-Type") or "").lower()
    assert "application/json" in ctype, f"Unexpected Content-Type={ctype}"

    try:
        data = r.json()
    except ValueError:
        pytest.fail("Response is not valid JSON")

    assert isinstance(data, dict)
    assert "url" in data, f"Missing key 'url'. Keys={list(data.keys())}"
    assert data["url"].startswith(settings.api_base_url), f"Unexpected url={data['url']}"
