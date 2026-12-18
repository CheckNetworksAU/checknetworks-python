# Check Networks API for Python

The official Python client for the [Check Networks API](https://api.checknetworks.tools/docs).
It is generated from the API's OpenAPI document, so every endpoint and field
is there, and it adds what every integration needs:

- **Signing in.** It gets an access token with your API key's Client ID and
  Client Secret, keeps it, and gets a new one shortly before it expires (a
  token lasts an hour). A `401` makes it get a new token and try once more.
- **Safe retries.** Every write (`POST`, `PUT`, `PATCH`, `DELETE`) carries an
  `Idempotency-Key`, so a retry never does the work twice. Send your own key
  to keep one across your own retries.
- **Waiting when asked.** A `429`, `503` or `409` with a `Retry-After` header
  is waited out and sent again, up to twice by default.

The client's version is the API document's version.

## Install

```
pip install checknetworks
```

Python 3.11 or later.

## Get a key

Build against the **sandbox** first: a separate copy of the platform where
nothing reaches a carrier. Its base URL is `https://api.checknetworks.dev/v2`.
Ask your Account Manager for one, then create an API key in the sandbox portal
under **Company Settings → Integrations → API Keys**. A sandbox secret starts
`cn_test_`. See [The API sandbox](https://api.checknetworks.tools/docs/start/sandbox/).

## Token, ping and a first read

```python
import os

import checknetworks
from checknetworks.api.account import get_account
from checknetworks.api.authentication import ping

cn = checknetworks.create_client(
    os.environ["CN_CLIENT_ID"],
    os.environ["CN_CLIENT_SECRET"],  # cn_test_…: the sandbox
    scope=["account:read"],
    base_url=checknetworks.SANDBOX_BASE_URL,  # https://api.checknetworks.dev/v2
)

# The token: fetched on the first call, or now if you ask for it.
cn.tokens.get()
print(cn.tokens.scopes)  # what the token really carries

# GET /ping: which key, account and environment answered.
me = ping.sync(client=cn)
print(me.result.account_id, me.result.environment)  # … sandbox

# GET /account: your account's details.
account = get_account.sync(client=cn)
print(account.result.client_number, account.result.status)
```

Leave out `base_url` and the client picks it from the secret: `cn_test_` is
the sandbox and `cn_live_` production. In production every call runs against
your real account, and a carrier write places a real order.

Every endpoint is a module under `checknetworks.api`, named by its
tag and operation, with `sync`, `sync_detailed`, `asyncio` and
`asyncio_detailed`. The `_detailed` forms return the status code and headers
too. A call answered with a status the document does not list raises
`checknetworks.errors.UnexpectedStatus`; pass
`raise_on_unexpected_status=False` to get `None` instead. A refused token
request raises `checknetworks.AuthError`.

A call that answers with a file (an invoice, credit note or receipt PDF, a
portal logo) returns a `File`; its bytes are in `.payload`:

```python
from checknetworks.api.account import get_invoice_pdf

pdf = get_invoice_pdf.sync(client=cn, invoice_id="INV-10042")
open("INV-10042.pdf", "wb").write(pdf.payload.read())
```

## Options

`create_client(client_id, client_secret, scope, *, base_url, max_retries=2,
max_retry_wait=60, timeout=30, raise_on_unexpected_status=True)`.
A `Retry-After` longer than `max_retry_wait` seconds is not waited: the
response comes back to you.

The client sends its calls with [httpx2](https://pydantic.dev/docs/httpx2/).
To use an HTTP client of your own, pass an `httpx2.Client` to
`set_httpx_client` (or an `httpx2.AsyncClient` with
`checknetworks.AsyncTransport` to `set_async_httpx_client`), with the base URL
and `transport=checknetworks.Transport(cn.tokens)`, so it still signs in, keys
its writes and waits out `Retry-After`. It replaces the client's own settings.
An `httpx.Client` does not work here: the client moved from httpx to httpx2.

## More

- [API reference](https://api.checknetworks.tools/docs/reference/): every endpoint, its scope and fields
- [Getting started, errors and limits](https://api.checknetworks.tools/docs/start/overview/)
- Support: support@checknetworks.com.au. Quote the `CN-Message-Id` header of the call.

## Licence

This library is MIT licensed: see [LICENSE](LICENSE). The Check Networks API
it calls is used under your agreement with Check Networks and the
[API Terms](https://help.checknetworks.tools/api/terms/).
