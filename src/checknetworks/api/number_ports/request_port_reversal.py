from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.request_port_reversal_body import RequestPortReversalBody
from ...models.request_port_reversal_response_201 import RequestPortReversalResponse201
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    reference: str,
    *,
    body: RequestPortReversalBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/ports/{reference}/reversal".format(reference=quote(str(reference), safe=""),),
    }

    _kwargs["files"] = body.to_multipart()


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | RequestPortReversalResponse201 | None:
    if response.status_code == 201:
        response_201 = RequestPortReversalResponse201.from_dict(response.json())



        return response_201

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | RequestPortReversalResponse201]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    reference: str,
    *,
    client: AuthenticatedClient,
    body: RequestPortReversalBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | RequestPortReversalResponse201]:
    """ Request a port's reversal

     >**Required Scope(s):** voice:update

    Asks us to reverse a completed port, in or out, so its numbers go back to
    where they were. Our team checks the customer's authorisation, sends the
    reversal to the other provider and records the outcome. Nothing changes on
    the port until then.

    Send `multipart/form-data` with the customer's authorisation as `file`, one
    PDF, JPEG or PNG up to 10 MB. It is virus-scanned and kept privately.

    - **Mobile numbers:** only when the customer did not authorise the port,
      and within 180 days of it completing. The authorisation can be at most
      60 days old.
    - **CAT C ports:** these have no reversal. The numbers move back by a new port.

    When a port-in is reversed, its numbers leave your account and their
    charges stop. A reversal fee may apply. When a port-out is reversed, the
    number comes back to your account and bills from then, with nothing charged
    for the time it was away.

    A port that can't be reversed, or that has a reversal in progress, is a
    `409` with the reason. A missing or refused field or file is a `422`, and
    so is any upload while our scanner can't be reached: send it again in a few
    minutes.

    In the sandbox a reversal stays `requested`: nobody works it.

    Args:
        reference (str):
        idempotency_key (str | Unset):
        body (RequestPortReversalBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RequestPortReversalResponse201]
     """


    kwargs = _get_kwargs(
        reference=reference,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    reference: str,
    *,
    client: AuthenticatedClient,
    body: RequestPortReversalBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | RequestPortReversalResponse201 | None:
    """ Request a port's reversal

     >**Required Scope(s):** voice:update

    Asks us to reverse a completed port, in or out, so its numbers go back to
    where they were. Our team checks the customer's authorisation, sends the
    reversal to the other provider and records the outcome. Nothing changes on
    the port until then.

    Send `multipart/form-data` with the customer's authorisation as `file`, one
    PDF, JPEG or PNG up to 10 MB. It is virus-scanned and kept privately.

    - **Mobile numbers:** only when the customer did not authorise the port,
      and within 180 days of it completing. The authorisation can be at most
      60 days old.
    - **CAT C ports:** these have no reversal. The numbers move back by a new port.

    When a port-in is reversed, its numbers leave your account and their
    charges stop. A reversal fee may apply. When a port-out is reversed, the
    number comes back to your account and bills from then, with nothing charged
    for the time it was away.

    A port that can't be reversed, or that has a reversal in progress, is a
    `409` with the reason. A missing or refused field or file is a `422`, and
    so is any upload while our scanner can't be reached: send it again in a few
    minutes.

    In the sandbox a reversal stays `requested`: nobody works it.

    Args:
        reference (str):
        idempotency_key (str | Unset):
        body (RequestPortReversalBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RequestPortReversalResponse201
     """


    return sync_detailed(
        reference=reference,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    reference: str,
    *,
    client: AuthenticatedClient,
    body: RequestPortReversalBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | RequestPortReversalResponse201]:
    """ Request a port's reversal

     >**Required Scope(s):** voice:update

    Asks us to reverse a completed port, in or out, so its numbers go back to
    where they were. Our team checks the customer's authorisation, sends the
    reversal to the other provider and records the outcome. Nothing changes on
    the port until then.

    Send `multipart/form-data` with the customer's authorisation as `file`, one
    PDF, JPEG or PNG up to 10 MB. It is virus-scanned and kept privately.

    - **Mobile numbers:** only when the customer did not authorise the port,
      and within 180 days of it completing. The authorisation can be at most
      60 days old.
    - **CAT C ports:** these have no reversal. The numbers move back by a new port.

    When a port-in is reversed, its numbers leave your account and their
    charges stop. A reversal fee may apply. When a port-out is reversed, the
    number comes back to your account and bills from then, with nothing charged
    for the time it was away.

    A port that can't be reversed, or that has a reversal in progress, is a
    `409` with the reason. A missing or refused field or file is a `422`, and
    so is any upload while our scanner can't be reached: send it again in a few
    minutes.

    In the sandbox a reversal stays `requested`: nobody works it.

    Args:
        reference (str):
        idempotency_key (str | Unset):
        body (RequestPortReversalBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RequestPortReversalResponse201]
     """


    kwargs = _get_kwargs(
        reference=reference,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    reference: str,
    *,
    client: AuthenticatedClient,
    body: RequestPortReversalBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | RequestPortReversalResponse201 | None:
    """ Request a port's reversal

     >**Required Scope(s):** voice:update

    Asks us to reverse a completed port, in or out, so its numbers go back to
    where they were. Our team checks the customer's authorisation, sends the
    reversal to the other provider and records the outcome. Nothing changes on
    the port until then.

    Send `multipart/form-data` with the customer's authorisation as `file`, one
    PDF, JPEG or PNG up to 10 MB. It is virus-scanned and kept privately.

    - **Mobile numbers:** only when the customer did not authorise the port,
      and within 180 days of it completing. The authorisation can be at most
      60 days old.
    - **CAT C ports:** these have no reversal. The numbers move back by a new port.

    When a port-in is reversed, its numbers leave your account and their
    charges stop. A reversal fee may apply. When a port-out is reversed, the
    number comes back to your account and bills from then, with nothing charged
    for the time it was away.

    A port that can't be reversed, or that has a reversal in progress, is a
    `409` with the reason. A missing or refused field or file is a `422`, and
    so is any upload while our scanner can't be reached: send it again in a few
    minutes.

    In the sandbox a reversal stays `requested`: nobody works it.

    Args:
        reference (str):
        idempotency_key (str | Unset):
        body (RequestPortReversalBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RequestPortReversalResponse201
     """


    return (await asyncio_detailed(
        reference=reference,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
