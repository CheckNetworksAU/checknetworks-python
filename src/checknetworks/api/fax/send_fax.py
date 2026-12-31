from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.send_fax_body import SendFaxBody
from ...models.send_fax_response_202 import SendFaxResponse202
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: SendFaxBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    params: dict[str, Any] = {}

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/fax/documents",
        "params": params,
    }

    _kwargs["files"] = body.to_multipart()


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SendFaxResponse202 | None:
    if response.status_code == 202:
        response_202 = SendFaxResponse202.from_dict(response.json())



        return response_202

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | SendFaxResponse202]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: SendFaxBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SendFaxResponse202]:
    """ Send a Fax

     >**Required Scope(s):** fax:send

    Sends a fax from one of your numbers that is on a fax plan. Send to one
    or more Australian landlines, mobiles and 13, 1300 and 1800 numbers. We
    send one fax per destination and bill each per page. A fax cannot be
    recalled.

    A key for one end user sends only from a number on one of that end user's
    fax plans. Any other number is refused as a number on no plan. We record
    each fax against that end user and bill it to you as usual.

    A fax your own key sends from a number on an end user's fax plan is
    recorded against that end user too. It shows in their fax history and
    their webhook endpoints get its events. One from your own fax plan is
    recorded against no end user.

    Send `multipart/form-data`. Documents are PDF or TIFF only, at most 5 of
    them, each at most 10 MB. If the cover page is on in your fax settings, it
    goes first and shows the subject, note and `replyEmail`.

    `Idempotency-Key` is required. Without one the call answers `400`. A retry
    with the same key returns the first send's faxes instead of faxing again.

    The call answers `202` with one fax per destination, each `pending`.
    Follow each one with `GET /fax/documents/{id}` or the `fax.sent` and
    `fax.failed` webhook events.

    The call answers `422` in these cases:

    - The number is not yours or not on a fax plan.
    - A destination cannot be faxed.
    - A document is the wrong type or too large.
    - There are too many documents.
    - A document fails the virus scan.

    In the [sandbox](https://api.checknetworks.tools/docs/start/sandbox/#fax), fax only the numbers set
    aside for fiction. Four of them have a fixed outcome. Any other destination answers `422` on `to`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (SendFaxBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SendFaxResponse202]
     """


    kwargs = _get_kwargs(
        body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    body: SendFaxBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | SendFaxResponse202 | None:
    """ Send a Fax

     >**Required Scope(s):** fax:send

    Sends a fax from one of your numbers that is on a fax plan. Send to one
    or more Australian landlines, mobiles and 13, 1300 and 1800 numbers. We
    send one fax per destination and bill each per page. A fax cannot be
    recalled.

    A key for one end user sends only from a number on one of that end user's
    fax plans. Any other number is refused as a number on no plan. We record
    each fax against that end user and bill it to you as usual.

    A fax your own key sends from a number on an end user's fax plan is
    recorded against that end user too. It shows in their fax history and
    their webhook endpoints get its events. One from your own fax plan is
    recorded against no end user.

    Send `multipart/form-data`. Documents are PDF or TIFF only, at most 5 of
    them, each at most 10 MB. If the cover page is on in your fax settings, it
    goes first and shows the subject, note and `replyEmail`.

    `Idempotency-Key` is required. Without one the call answers `400`. A retry
    with the same key returns the first send's faxes instead of faxing again.

    The call answers `202` with one fax per destination, each `pending`.
    Follow each one with `GET /fax/documents/{id}` or the `fax.sent` and
    `fax.failed` webhook events.

    The call answers `422` in these cases:

    - The number is not yours or not on a fax plan.
    - A destination cannot be faxed.
    - A document is the wrong type or too large.
    - There are too many documents.
    - A document fails the virus scan.

    In the [sandbox](https://api.checknetworks.tools/docs/start/sandbox/#fax), fax only the numbers set
    aside for fiction. Four of them have a fixed outcome. Any other destination answers `422` on `to`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (SendFaxBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SendFaxResponse202
     """


    return sync_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: SendFaxBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SendFaxResponse202]:
    """ Send a Fax

     >**Required Scope(s):** fax:send

    Sends a fax from one of your numbers that is on a fax plan. Send to one
    or more Australian landlines, mobiles and 13, 1300 and 1800 numbers. We
    send one fax per destination and bill each per page. A fax cannot be
    recalled.

    A key for one end user sends only from a number on one of that end user's
    fax plans. Any other number is refused as a number on no plan. We record
    each fax against that end user and bill it to you as usual.

    A fax your own key sends from a number on an end user's fax plan is
    recorded against that end user too. It shows in their fax history and
    their webhook endpoints get its events. One from your own fax plan is
    recorded against no end user.

    Send `multipart/form-data`. Documents are PDF or TIFF only, at most 5 of
    them, each at most 10 MB. If the cover page is on in your fax settings, it
    goes first and shows the subject, note and `replyEmail`.

    `Idempotency-Key` is required. Without one the call answers `400`. A retry
    with the same key returns the first send's faxes instead of faxing again.

    The call answers `202` with one fax per destination, each `pending`.
    Follow each one with `GET /fax/documents/{id}` or the `fax.sent` and
    `fax.failed` webhook events.

    The call answers `422` in these cases:

    - The number is not yours or not on a fax plan.
    - A destination cannot be faxed.
    - A document is the wrong type or too large.
    - There are too many documents.
    - A document fails the virus scan.

    In the [sandbox](https://api.checknetworks.tools/docs/start/sandbox/#fax), fax only the numbers set
    aside for fiction. Four of them have a fixed outcome. Any other destination answers `422` on `to`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (SendFaxBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SendFaxResponse202]
     """


    kwargs = _get_kwargs(
        body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    body: SendFaxBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | SendFaxResponse202 | None:
    """ Send a Fax

     >**Required Scope(s):** fax:send

    Sends a fax from one of your numbers that is on a fax plan. Send to one
    or more Australian landlines, mobiles and 13, 1300 and 1800 numbers. We
    send one fax per destination and bill each per page. A fax cannot be
    recalled.

    A key for one end user sends only from a number on one of that end user's
    fax plans. Any other number is refused as a number on no plan. We record
    each fax against that end user and bill it to you as usual.

    A fax your own key sends from a number on an end user's fax plan is
    recorded against that end user too. It shows in their fax history and
    their webhook endpoints get its events. One from your own fax plan is
    recorded against no end user.

    Send `multipart/form-data`. Documents are PDF or TIFF only, at most 5 of
    them, each at most 10 MB. If the cover page is on in your fax settings, it
    goes first and shows the subject, note and `replyEmail`.

    `Idempotency-Key` is required. Without one the call answers `400`. A retry
    with the same key returns the first send's faxes instead of faxing again.

    The call answers `202` with one fax per destination, each `pending`.
    Follow each one with `GET /fax/documents/{id}` or the `fax.sent` and
    `fax.failed` webhook events.

    The call answers `422` in these cases:

    - The number is not yours or not on a fax plan.
    - A destination cannot be faxed.
    - A document is the wrong type or too large.
    - There are too many documents.
    - A document fails the virus scan.

    In the [sandbox](https://api.checknetworks.tools/docs/start/sandbox/#fax), fax only the numbers set
    aside for fiction. Four of them have a fixed outcome. Any other destination answers `422` on `to`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (SendFaxBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SendFaxResponse202
     """


    return (await asyncio_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
