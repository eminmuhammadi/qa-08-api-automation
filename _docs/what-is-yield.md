# Understanding `yield` and Generator Fixtures in Python (Beginner Friendly)

This document explains:

- The difference between `return` and `yield`
- What a **generator function** is
- Simple examples of `yield`
- How `yield` is used in a **pytest fixture** like your `petstore_api` example

---

## 1. `return` vs `yield`

### Normal function with `return`

A normal function runs from top to bottom and then stops when it hits `return`.

```python
def add(a, b):
    result = a + b
    return result  # function ends here

x = add(2, 3)  # x = 5
```

- `return` sends a value back.
- After `return`, the function **cannot continue**; it is finished.

### Generator function with `yield`

If a function uses `yield`, it becomes a **generator function**.

```python
def count_to_three():
    yield 1
    yield 2
    yield 3

gen = count_to_three()     # gen is a generator object
print(next(gen))           # 1
print(next(gen))           # 2
print(next(gen))           # 3
```

- Each `yield`:
  - Sends one value out.
  - **Pauses** the function and remembers where it was.
- Calling `next(gen)` makes it continue from the last pause to the next `yield`.

You can also loop over a generator:

```python
for value in count_to_three():
    print(value)
# prints: 1, then 2, then 3
```

---

## 2. Why Use `yield`? (Simple Intuition)

Think of `yield` as “streaming” values one by one instead of building everything at once.

Example: generator that counts up to `n`:

```python
def count_up_to(n):
    current = 1
    while current <= n:
        yield current   # send current value out and pause
        current += 1

for num in count_up_to(5):
    print(num)
# prints 1 2 3 4 5
```

Benefits:

- Uses less memory because it does **not** create a whole list in advance.
- Can represent very large or even infinite sequences (like a Fibonacci generator).

---

## 3. `yield` in pytest Fixtures (Setup + Teardown)

Now connect this to your code.

Your fixture:

```python
import os
from playwright.sync_api import sync_playwright
import pytest

os.environ["DEBUG"] = "pw:api"
os.environ["PWDEBUG"] = "1"

BASE_URL_V2 = "https://petstore.swagger.io"

@pytest.fixture(scope="session")
def petstore_api():
    with sync_playwright() as p:
        request_context = p.request.new_context(
            base_url=BASE_URL_V2,
            extra_http_headers={
                "Accept": "application/json",
                "Content-Type": "application/json",
            },
            ignore_https_errors=True,
        )

        yield request_context
        request_context.dispose()
```

### How pytest treats `yield` in a fixture

In pytest, a fixture that uses `yield` is split into two phases:

1. **Setup phase**: code **before** `yield`  
2. **Teardown (cleanup) phase**: code **after** `yield`

For `petstore_api`:

1. **Setup (before `yield`)**

   ```python
   with sync_playwright() as p:
       request_context = p.request.new_context(...)
   ```

   - Starts Playwright.
   - Creates `request_context` for talking to the Petstore API.

2. **Value given to tests**

   ```python
   yield request_context
   ```

   - This is what test functions receive as the `petstore_api` fixture value.
   - Tests can now do things like:

     ```python
     def test_get_pet(petstore_api):
         response = petstore_api.get("/v2/pet/1")
         assert response.ok
     ```

3. **Teardown (after `yield`)**

   ```python
   request_context.dispose()
   ```

   - Runs **after all tests that use this fixture are done** (because `scope="session"`).
   - Cleans up the HTTP context and resources.

### Why not use `return` here?

If you wrote:

```python
@pytest.fixture(scope="session")
def petstore_api():
    with sync_playwright() as p:
        request_context = p.request.new_context(...)
        return request_context
        request_context.dispose()  # never runs!
```

- The function would stop at `return`.
- Cleanup code after `return` would never execute.
- You might leak resources.

Using `yield`:

- Gives pytest a pause point.
- Pytest runs setup → yields value to tests → then resumes after `yield` to run teardown.

So in plain words:

> In a pytest fixture, `yield` means:  
> “Here is the object for the test. When the tests are done, continue and run the cleanup code.”

---

## 4. A Minimal pytest Fixture Example with `yield`

Here is a tiny example you can show students to see the order of execution:

```python
import pytest

@pytest.fixture
def my_resource():
    print("1. Setup: create resource")
    resource = "I am a resource"

    yield resource  # give resource to the test, then pause here

    print("3. Teardown: clean up resource")

def test_example(my_resource):
    print("2. Test is running with:", my_resource)
```

If you run this test, the output order is:

1. `1. Setup: create resource`
2. `2. Test is running with: I am a resource`
3. `3. Teardown: clean up resource`

This helps students see very clearly:

- Setup → `yield` → Test → Teardown.

---

## 5. How to Explain This to Beginners (Suggested Wording)

You can tell your students:

- A normal function with `return` runs once and then stops.
- A function with `yield` is a **generator**:
  - It can **pause** and **resume**.
  - It can give back **many values over time**, not just one.
- In pytest fixtures:
  - Code **before** `yield` is setup.
  - The value you `yield` is what the test receives.
  - Code **after** `yield` is cleanup (teardown).