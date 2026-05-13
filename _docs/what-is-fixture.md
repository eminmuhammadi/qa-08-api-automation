# What is a Test Fixture?

A test fixture is the fixed environment and setup needed to run a test reliably and consistently. It's everything that must be in place before your test runs — and cleaned up after it finishes.

Real-World Analogy

Think of a lab experiment. Before testing a chemical reaction, you prepare clean test tubes, the right solutions, and controlled temperature. That preparation is the fixture. After the experiment, you clean up. Pytest fixtures do exactly this — but for software tests.

```py
import pytest

@pytest.fixture
def sample_data():
    # 1. SETUP — prepare data before the test
    data = {"name": "Emin"}

    # 2. PROVIDE — hand it to the test
    yield data

    # 3. TEARDOWN — clean up after the test
    data.clear()


def test_name(sample_data):
    # pytest automatically injects `sample_data` here
    assert sample_data["name"] == "Emin"
```

Fixture Scopes
The scope parameter controls how often the fixture is created and destroyed:

- `class` Each test class	
- `module` Each test file
- `session` Entire test run

```py
@pytest.fixture(scope="session")  # runs ONCE for all tests
def petstore_api():
    ...
```