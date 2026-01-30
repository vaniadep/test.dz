import pytest

def pytest_addoption(parser):
    parser.addoption(
        "--base-url",
        action="store",
        default="https://jsonplaceholder.typicode.com",
        help="Базовый URL для тестов API"
    )

@pytest.fixture
def base_url(request):
    return request.config.getoption("--base-url")
