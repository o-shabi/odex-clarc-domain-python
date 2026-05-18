from oclarcdo.value_objects import PagedRequest, PagedResponse


def test_paged_request_clamps_values() -> None:
    request = PagedRequest(page=0, page_size=900)
    assert request.page == 1
    assert request.page_size == 512
    assert request.skip_count == 0


def test_paged_request_skip_count() -> None:
    request = PagedRequest(page=3, page_size=10)
    assert request.skip_count == 20


def test_paged_response() -> None:
    response = PagedResponse(data=["a", "b"], total=10)
    assert response.data == ["a", "b"]
    assert response.total == 10
