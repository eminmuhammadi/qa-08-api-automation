### How `with sync_playwright() as p:` and `yield` Work Together

Look at this part of your fixture:

```python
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

#### 1. What `with sync_playwright() as p:` does

- `sync_playwright()` starts Playwright and returns an object that lets you create browsers, contexts, or API request contexts.
- The `with ... as p:` syntax is a **context manager**:
  - Code **inside** the `with` block runs while Playwright is active.
  - When the `with` block finishes, Playwright is automatically cleaned up (closed).

So this line:

```python
with sync_playwright() as p:
```

means:

> “Start Playwright, call it `p`, run the indented code using `p`, and when I’m done with this block, shut Playwright down safely.”

Inside that block you do:

```python
request_context = p.request.new_context(...)
```

So `p` is the Playwright controller, and `p.request.new_context(...)` creates an HTTP client configured to talk to your Petstore API.

#### 2. How `with` and `yield` interact in this fixture

Execution order for a test that uses `petstore_api`:

1. **Enter the `with` block**

   ```python
   with sync_playwright() as p:
   ```

   - Playwright starts.
   - `p` is ready.

2. **Create the request context**

   ```python
   request_context = p.request.new_context(...)
   ```

3. **Pause at `yield` and give value to the test**

   ```python
   yield request_context
   ```

   - Pytest gives `request_context` to the test function as the `petstore_api` fixture.
   - The fixture is paused here; the `with` block is still active, so Playwright is still running.

4. **After the test(s) finish**, resume after `yield`:

   ```python
   request_context.dispose()
   ```

   - You explicitly dispose the request context.

5. **Exit the `with` block**

   - When the function finishes (after `request_context.dispose()`), the `with sync_playwright() as p:` block ends.
   - Exiting the `with` block automatically shuts down Playwright.

So, very compactly:

- `with sync_playwright() as p:`  
  Manages the **lifetime of Playwright**.

- `yield request_context`  
  Marks the point where pytest:
  - Uses the created `request_context` in tests (while `p` is still alive),
  - Then comes back to run cleanup and let the `with` block close Playwright.

You can tell students:

> “`with sync_playwright() as p:` opens Playwright for the duration of the fixture, and `yield` hands the prepared `request_context` to the tests in the middle of that block. After the tests run, the code after `yield` runs, and then leaving the `with` block shuts Playwright down.”