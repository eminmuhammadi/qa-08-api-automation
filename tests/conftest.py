import os
from playwright.sync_api import sync_playwright
import pytest

os.environ["DEBUG"] = "pw:api"
os.environ["PWDEBUG"] = "1"

BASE_URL = "https://fakestoreapi.com"


@pytest.fixture(scope="session")
def fakestore_api():
    with sync_playwright() as p:
        # https://playwright.dev/python/docs/api/class-apirequestcontext
        request_context = p.request.new_context(
            base_url=BASE_URL,
            extra_http_headers={
                "Accept": "application/json",
                "Content-Type": "application/json",
            },
            ignore_https_errors=True,
        )

        yield request_context
        request_context.dispose()
