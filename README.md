# Tabstack Python API library

<!-- prettier-ignore -->
[![PyPI version](https://img.shields.io/pypi/v/tabstack.svg?label=pypi%20(stable))](https://pypi.org/project/tabstack/)

Give your model the web without giving up your privacy. Never trained on. Private by default. Built by Mozilla.

The Tabstack Python library provides convenient access to the Tabstack REST API from any Python 3.9+
application. The library includes type definitions for all request params and response fields,
and offers both synchronous and asynchronous clients powered by [httpx](https://github.com/encode/httpx).

It is generated with [Stainless](https://www.stainless.com/).

## Documentation

The full API of this library can be found in [api.md](api.md).

## Installation

```sh
# install from PyPI
pip install tabstack
```

## Usage

The full API of this library can be found in [api.md](api.md).

```python
import os
import sys
from tabstack import Tabstack

client = Tabstack(
    api_key=os.environ.get("TABSTACK_API_KEY"),  # This is the default and can be omitted
)

stream = client.agent.research(
    query="What are the latest developments in quantum computing?",
)

for event in stream:
    if event.event == "complete":
        print(event.data.report)
    elif event.event == "error":
        print(event.data.message, file=sys.stderr)
```

While you can provide an `api_key` keyword argument,
we recommend using [python-dotenv](https://pypi.org/project/python-dotenv/)
to add `TABSTACK_API_KEY="My API Key"` to your `.env` file
so that your API Key is not stored in source control.

## Async usage

Simply import `AsyncTabstack` instead of `Tabstack` and use `await` with each API call:

```python
import os
import asyncio
from tabstack import AsyncTabstack

client = AsyncTabstack(
    api_key=os.environ.get("TABSTACK_API_KEY"),  # This is the default and can be omitted
)


async def main() -> None:
    stream = await client.agent.automate(
        task="Find the top 3 trending repositories and extract their names, descriptions, and star counts",
        url="https://github.com/trending",
    )
    async for event in stream:
        if event.event == "complete":
            print(event.data.final_answer)


asyncio.run(main())
```

Functionality between the synchronous and asynchronous clients is otherwise identical.

`client.agent.automate()` and `client.agent.research()` always stream. They return a `Stream` (or `AsyncStream`) of `AutomateEvent` or `ResearchEvent`, and the final result arrives in the `complete` event. Both unions include an `error` event.

### With aiohttp

By default, the async client uses `httpx` for HTTP requests. However, for improved concurrency performance you may also use `aiohttp` as the HTTP backend.

You can enable this by installing `aiohttp`:

```sh
# install from PyPI
pip install tabstack[aiohttp]
```

Then you can enable it by instantiating the client with `http_client=DefaultAioHttpClient()`:

```python
import os
import asyncio
from tabstack import DefaultAioHttpClient
from tabstack import AsyncTabstack


async def main() -> None:
    async with AsyncTabstack(
        api_key=os.environ.get("TABSTACK_API_KEY"),  # This is the default and can be omitted
        http_client=DefaultAioHttpClient(),
    ) as client:
        stream = await client.agent.automate(
            task="Find the top 3 trending repositories and extract their names, descriptions, and star counts",
            url="https://github.com/trending",
        )
        async for event in stream:
            if event.event == "complete":
                print(event.data.final_answer)


asyncio.run(main())
```

## Using types

Nested request parameters are [TypedDicts](https://docs.python.org/3/library/typing.html#typing.TypedDict). Responses are [Pydantic models](https://docs.pydantic.dev) which also provide helper methods for things like:

- Serializing back into JSON, `model.to_json()`
- Converting to a dictionary, `model.to_dict()`

Typed requests and responses provide autocomplete and documentation within your editor. If you would like to see type errors in VS Code to help catch bugs earlier, set `python.analysis.typeCheckingMode` to `basic`.

## Nested params

Nested parameters are dictionaries, typed using `TypedDict`, for example:

```python
from tabstack import Tabstack

client = Tabstack()

stream = client.agent.automate(
    task="Find the top 3 trending repositories and extract their names, descriptions, and star counts",
    url="https://github.com/trending",
    geo_target={"country": "US"},
)
for event in stream:
    if event.event == "complete":
        print(event.data.final_answer)
```

## Handling errors

When the library is unable to connect to the API (for example, due to network connection problems or a timeout), a subclass of `tabstack.APIConnectionError` is raised.

When the API returns a non-success status code (that is, 4xx or 5xx
response), a subclass of `tabstack.APIStatusError` is raised, containing `status_code` and `response` properties.

All errors inherit from `tabstack.APIError`.

```python
import tabstack
from tabstack import Tabstack

client = Tabstack()

try:
    stream = client.agent.automate(
        task="Find the top 3 trending repositories and extract their names, descriptions, and star counts",
        url="https://github.com/trending",
    )
    for event in stream:
        if event.event == "complete":
            if event.data.success:
                print(event.data.final_answer)
            elif event.data.error is not None:
                print(event.data.error.message)
        elif event.event == "error":
            print(event.data.error.message)
except tabstack.APIConnectionError as e:
    print("The server could not be reached")
    print(e.__cause__)  # an underlying Exception, likely raised within httpx.
except tabstack.RateLimitError as e:
    print("A 429 status code was received; we should back off a bit.")
except tabstack.APIStatusError as e:
    print("Another non-200-range status code was received")
    print(e.status_code)
    print(e.response)
```

Errors the API reports after the stream opens arrive as events in the stream (an `error` event, or a `complete` event with `success: false`), not as a raised `APIError`. A network failure while you iterate the stream raises an `httpx` exception, such as `httpx.ReadTimeout`, from the loop.

Error codes are as follows:

| Status Code | Error Type                 |
| ----------- | -------------------------- |
| 400         | `BadRequestError`          |
| 401         | `AuthenticationError`      |
| 403         | `PermissionDeniedError`    |
| 404         | `NotFoundError`            |
| 422         | `UnprocessableEntityError` |
| 429         | `RateLimitError`           |
| >=500       | `InternalServerError`      |
| N/A         | `APIConnectionError`       |

### Retries

Certain errors are automatically retried 2 times by default, with a short exponential backoff.
Connection errors (for example, due to a network connectivity problem), 408 Request Timeout, 409 Conflict,
429 Rate Limit, and >=500 Internal errors are all retried by default.

You can use the `max_retries` option to configure or disable retry settings:

```python
from tabstack import Tabstack

# Configure the default for all requests:
client = Tabstack(
    # default is 2
    max_retries=0,
)

# Or, configure per-request:
stream = client.with_options(max_retries=5).agent.automate(
    task="Find the top 3 trending repositories and extract their names, descriptions, and star counts",
)
for event in stream:
    if event.event == "complete":
        print(event.data.final_answer)
```

### Timeouts

By default requests time out after 1 minute. `client.agent.automate()` and `client.agent.research()` default to 10 minutes unless you set a timeout on the client, with `with_options`, or on the call. During a stream, the timeout applies to each read between events; a read that times out mid-stream raises `httpx.ReadTimeout` from the loop and is not retried. You can configure this with a `timeout` option,
which accepts a float or an [`httpx.Timeout`](https://www.python-httpx.org/advanced/timeouts/#fine-tuning-the-configuration) object:

```python
import httpx
from tabstack import Tabstack

# Configure the default for all requests:
client = Tabstack(
    # 20 seconds (default is 1 minute)
    timeout=20.0,
)

# More granular control:
client = Tabstack(
    timeout=httpx.Timeout(60.0, read=5.0, write=10.0, connect=2.0),
)

# Override per-request:
stream = client.with_options(timeout=900.0).agent.automate(
    task="Find the top 3 trending repositories and extract their names, descriptions, and star counts",
)
for event in stream:
    if event.event == "complete":
        print(event.data.final_answer)
```

If a request times out before the response (or the stream) opens, an `APITimeoutError` is thrown.

Note that requests that time out before the response opens are [retried twice by default](#retries).

## Advanced

### Logging

We use the standard library [`logging`](https://docs.python.org/3/library/logging.html) module.

You can enable logging by setting the environment variable `TABSTACK_LOG` to `info`.

```shell
$ export TABSTACK_LOG=info
```

Or to `debug` for more verbose logging.

### How to tell whether `None` means `null` or missing

In an API response, a field may be explicitly `null`, or missing entirely; in either case, its value is `None` in this library. You can differentiate the two cases with `.model_fields_set`:

```py
if response.my_field is None:
  if 'my_field' not in response.model_fields_set:
    print('Got json like {}, without a "my_field" key present at all.')
  else:
    print('Got json like {"my_field": null}.')
```

### Accessing raw response data (e.g. headers)

The "raw" Response object can be accessed by prefixing `.with_raw_response.` to any HTTP method call, e.g.,

```py
from tabstack import Tabstack

client = Tabstack()
response = client.agent.with_raw_response.automate(
    task="Find the top 3 trending repositories and extract their names, descriptions, and star counts",
)
print(response.headers.get('X-My-Header'))

stream = response.parse()  # get the object that `agent.automate()` would have returned
for event in stream:
    if event.event == "complete":
        print(event.data.final_answer)
```

These methods return an [`APIResponse`](https://github.com/Mozilla-Ocho/tabstack-python/tree/main/src/tabstack/_response.py) object.

The async client returns an [`AsyncAPIResponse`](https://github.com/Mozilla-Ocho/tabstack-python/tree/main/src/tabstack/_response.py) with the same structure, the only difference being `await`able methods for reading the response content.

#### `.with_streaming_response`

The above interface eagerly reads the full response body when you make the request, which may not always be what you want. Streaming methods are the exception: for `client.agent.automate()` and `client.agent.research()`, `parse()` returns the event `Stream`, which reads the body as you iterate it.

To stream the response body, use `.with_streaming_response` instead, which requires a context manager and only reads the response body once you call `.read()`, `.text()`, `.json()`, `.iter_bytes()`, `.iter_text()`, `.iter_lines()` or `.parse()`. In the async client, these are async methods.

```python
with client.agent.with_streaming_response.automate(
    task="Find the top 3 trending repositories and extract their names, descriptions, and star counts",
) as response:
    print(response.headers.get("X-My-Header"))

    for line in response.iter_lines():
        print(line)
```

The context manager is required so that the response will reliably be closed.

### Making custom/undocumented requests

This library is typed for convenient access to the documented API.

If you need to access undocumented endpoints, params, or response properties, the library can still be used.

#### Undocumented endpoints

To make requests to undocumented endpoints, you can make requests using `client.get`, `client.post`, and other
http verbs. Options on the client will be respected (such as retries) when making this request.

```py
import httpx

response = client.post(
    "/foo",
    cast_to=httpx.Response,
    body={"my_param": True},
)

print(response.headers.get("x-foo"))
```

#### Undocumented request params

If you want to explicitly send an extra param, you can do so with the `extra_query`, `extra_body`, and `extra_headers` request
options.

#### Undocumented response properties

To access undocumented response properties, you can access the extra fields like `response.unknown_prop`. You
can also get all the extra fields on the Pydantic model as a dict with
[`response.model_extra`](https://docs.pydantic.dev/latest/api/base_model/#pydantic.BaseModel.model_extra).

### Configuring the HTTP client

You can directly override the [httpx client](https://www.python-httpx.org/api/#client) to customize it for your use case, including:

- Support for [proxies](https://www.python-httpx.org/advanced/proxies/)
- Custom [transports](https://www.python-httpx.org/advanced/transports/)
- Additional [advanced](https://www.python-httpx.org/advanced/clients/) functionality

```python
import httpx
from tabstack import Tabstack, DefaultHttpxClient

client = Tabstack(
    # Or use the `TABSTACK_BASE_URL` env var
    base_url="http://my.test.server.example.com:8083",
    http_client=DefaultHttpxClient(
        proxy="http://my.test.proxy.example.com",
        transport=httpx.HTTPTransport(local_address="0.0.0.0"),
    ),
)
```

You can also customize the client on a per-request basis by using `with_options()`:

```python
client.with_options(http_client=DefaultHttpxClient(...))
```

### Managing HTTP resources

By default the library closes underlying HTTP connections whenever the client is [garbage collected](https://docs.python.org/3/reference/datamodel.html#object.__del__). You can manually close the client using the `.close()` method if desired, or with a context manager that closes when exiting.

```py
from tabstack import Tabstack

with Tabstack() as client:
  # make requests here
  ...

# HTTP client is now closed
```

## Versioning

This package generally follows [SemVer](https://semver.org/spec/v2.0.0.html) conventions, though certain backwards-incompatible changes may be released as minor versions:

1. Changes that only affect static types, without breaking runtime behavior.
2. Changes to library internals which are technically public but not intended or documented for external use. _(Please open a GitHub issue to let us know if you are relying on such internals.)_
3. Changes that we do not expect to impact the vast majority of users in practice.

We take backwards-compatibility seriously and work hard to ensure you can rely on a smooth upgrade experience.

### Determining the installed version

If you've upgraded to the latest version but aren't seeing any new features you were expecting then your python environment is likely still using an older version.

You can determine the version that is being used at runtime with:

```py
import tabstack
print(tabstack.__version__)
```

## Feedback

Report a problem or request a feature in [tabstack-feedback](https://github.com/Mozilla-Ocho/tabstack-feedback/issues/new/choose). Include the SDK version (`tabstack.__version__`) and, when relevant, the `x-trace-id` response header: on a raised `APIStatusError`, read `e.response.headers.get("x-trace-id")` (see [Handling errors](#handling-errors)); on a successful or streaming response, see [Accessing raw response data](#accessing-raw-response-data-eg-headers). Never paste API keys or personal data into an issue.

## Requirements

Python 3.9 or higher.

## Contributing

See [the contributing documentation](./CONTRIBUTING.md).
