from gom_tuyen import find_route

ROUTES = ["BT-02", "Q1-01", "Q1-07", "Q3-02", "TD-05", "TD-11"]


def test_find_existing_routes():
    assert find_route(ROUTES, "Q1-07") == 2
    assert find_route(ROUTES, "BT-02") == 0
    assert find_route(ROUTES, "Q1-01") == 1
    assert find_route(ROUTES, "TD-11") == 5


def test_find_missing_routes():
    assert find_route(ROUTES, "Q2-04") is None
    assert find_route(ROUTES, "AA-00") is None
    assert find_route(ROUTES, "ZZ-99") is None


def test_empty_and_single_route():
    assert find_route([], "Q1-07") is None
    assert find_route(["Q1-07"], "Q1-07") == 0
    assert find_route(["Q1-07"], "AA-00") is None
    assert find_route(["Q1-07"], "ZZ-99") is None


def test_two_routes():
    two = ["BT-02", "TD-11"]
    assert find_route(two, "BT-02") == 0
    assert find_route(two, "TD-11") == 1
    assert find_route(two, "AA-00") is None
    assert find_route(two, "Q1-01") is None
    assert find_route(two, "ZZ-99") is None
