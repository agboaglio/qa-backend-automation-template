import pytest


@pytest.mark.data
def test_spanner_can_run_simple_query(spanner):
    row = spanner.fetch_one("SELECT 1 AS one")
    assert row is not None
    assert row[0] == 1
