from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.send_fax_body import SendFaxBody
from ...models.send_fax_response_202 import SendFaxResponse202
from typing import cast



def _get_kwargs(
    *,
    body: SendFaxBody,
    idempotency_key: str,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/fax/documents",
    }

    _kwargs["files"] = body.to_multipart()

    headers["Content-Type"] = "multipart/form-data; boundary=+++"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | SendFaxResponse202 | None:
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

    if response.status_code == 501:
        response_501 = Error.from_dict(response.json())



        return response_501

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | SendFaxResponse202]:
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
    idempotency_key: str,

) -> Response[Error | SendFaxResponse202]:
    """ Send a Fax

     >**Required Scope(s):** voice:create

    Send from one of your numbers that is on a fax plan, to one or more
    Australian landlines, mobiles and 13, 1300 and 1800 numbers: one fax per
    destination, each billed per page. A fax cannot be recalled.

    Send `multipart/form-data`. Documents are PDF or TIFF only, at most 5
    of them, each at most 10 MB. A cover page, when it is on in your fax
    settings, goes first and shows the subject, note and `replyEmail`.

    **`Idempotency-Key` is required** (`400` without one): a retry with the
    same key returns the first send's faxes instead of faxing again.

    `202` with one fax per destination, `pending`. Follow each with
    `GET /fax/documents/{id}` or the `fax.sent` and `fax.failed` webhook
    events. `422` when the number is not yours or not on a fax plan, a
    destination cannot be faxed, a document is the wrong type or too large,
    there are too many, or a document fails the virus scan.

    Args:
        idempotency_key (str):
        body (SendFaxBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SendFaxResponse202]
     """


    kwargs = _get_kwargs(
        body=body,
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
    idempotency_key: str,

) -> Error | SendFaxResponse202 | None:
    """ Send a Fax

     >**Required Scope(s):** voice:create

    Send from one of your numbers that is on a fax plan, to one or more
    Australian landlines, mobiles and 13, 1300 and 1800 numbers: one fax per
    destination, each billed per page. A fax cannot be recalled.

    Send `multipart/form-data`. Documents are PDF or TIFF only, at most 5
    of them, each at most 10 MB. A cover page, when it is on in your fax
    settings, goes first and shows the subject, note and `replyEmail`.

    **`Idempotency-Key` is required** (`400` without one): a retry with the
    same key returns the first send's faxes instead of faxing again.

    `202` with one fax per destination, `pending`. Follow each with
    `GET /fax/documents/{id}` or the `fax.sent` and `fax.failed` webhook
    events. `422` when the number is not yours or not on a fax plan, a
    destination cannot be faxed, a document is the wrong type or too large,
    there are too many, or a document fails the virus scan.

    Args:
        idempotency_key (str):
        body (SendFaxBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SendFaxResponse202
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: SendFaxBody,
    idempotency_key: str,

) -> Response[Error | SendFaxResponse202]:
    """ Send a Fax

     >**Required Scope(s):** voice:create

    Send from one of your numbers that is on a fax plan, to one or more
    Australian landlines, mobiles and 13, 1300 and 1800 numbers: one fax per
    destination, each billed per page. A fax cannot be recalled.

    Send `multipart/form-data`. Documents are PDF or TIFF only, at most 5
    of them, each at most 10 MB. A cover page, when it is on in your fax
    settings, goes first and shows the subject, note and `replyEmail`.

    **`Idempotency-Key` is required** (`400` without one): a retry with the
    same key returns the first send's faxes instead of faxing again.

    `202` with one fax per destination, `pending`. Follow each with
    `GET /fax/documents/{id}` or the `fax.sent` and `fax.failed` webhook
    events. `422` when the number is not yours or not on a fax plan, a
    destination cannot be faxed, a document is the wrong type or too large,
    there are too many, or a document fails the virus scan.

    Args:
        idempotency_key (str):
        body (SendFaxBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SendFaxResponse202]
     """


    kwargs = _get_kwargs(
        body=body,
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
    idempotency_key: str,

) -> Error | SendFaxResponse202 | None:
    """ Send a Fax

     >**Required Scope(s):** voice:create

    Send from one of your numbers that is on a fax plan, to one or more
    Australian landlines, mobiles and 13, 1300 and 1800 numbers: one fax per
    destination, each billed per page. A fax cannot be recalled.

    Send `multipart/form-data`. Documents are PDF or TIFF only, at most 5
    of them, each at most 10 MB. A cover page, when it is on in your fax
    settings, goes first and shows the subject, note and `replyEmail`.

    **`Idempotency-Key` is required** (`400` without one): a retry with the
    same key returns the first send's faxes instead of faxing again.

    `202` with one fax per destination, `pending`. Follow each with
    `GET /fax/documents/{id}` or the `fax.sent` and `fax.failed` webhook
    events. `422` when the number is not yours or not on a fax plan, a
    destination cannot be faxed, a document is the wrong type or too large,
    there are too many, or a document fails the virus scan.

    Args:
        idempotency_key (str):
        body (SendFaxBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SendFaxResponse202
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
