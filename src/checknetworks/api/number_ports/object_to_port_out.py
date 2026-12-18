from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.object_to_port_out_body import ObjectToPortOutBody
from ...models.object_to_port_out_response_200 import ObjectToPortOutResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    reference: str,
    *,
    body: ObjectToPortOutBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/ports/{reference}/object".format(reference=quote(str(reference), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ObjectToPortOutResponse200 | None:
    if response.status_code == 200:
        response_200 = ObjectToPortOutResponse200.from_dict(response.json())



        return response_200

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ObjectToPortOutResponse200]:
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
    body: ObjectToPortOutBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | ObjectToPortOutResponse200]:
    """ Object to a Port-Out to Another Check Networks Client

     >**Required Scope(s):** voice:update

    Objects to one of your numbers moving to another Check Networks client.
    Such a port-out is processed in-house, so no staff member answers it for
    you: you have one business day, on your account's calendar, until its
    `respondBy`. We send `port.objectionWindowOpened` when it opens.

    Object only on the standard grounds, by `code`:

    - `001`: Number Not Found.
    - `003`: Inactive Service.
    - `004`: Disconnected Service.
    - `005`: Complex Service.

    The port-out moves to `rejected` with the code, the other client's port
    is rejected with the code's words, and the number stays with you. Your
    `note` stays with us: the other client never sees it, and neither side
    is told who the other is. We send the step as `order.statusChanged`.

    Without an objection, the number moves at the port-out's `scheduledFor`.

    Once `respondBy` has passed, or on a port-out from another carrier, which
    our team works, or on a port-in, it is a 409 with the reason.

    Args:
        reference (str):
        idempotency_key (str | Unset):
        body (ObjectToPortOutBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ObjectToPortOutResponse200]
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
    body: ObjectToPortOutBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | ObjectToPortOutResponse200 | None:
    """ Object to a Port-Out to Another Check Networks Client

     >**Required Scope(s):** voice:update

    Objects to one of your numbers moving to another Check Networks client.
    Such a port-out is processed in-house, so no staff member answers it for
    you: you have one business day, on your account's calendar, until its
    `respondBy`. We send `port.objectionWindowOpened` when it opens.

    Object only on the standard grounds, by `code`:

    - `001`: Number Not Found.
    - `003`: Inactive Service.
    - `004`: Disconnected Service.
    - `005`: Complex Service.

    The port-out moves to `rejected` with the code, the other client's port
    is rejected with the code's words, and the number stays with you. Your
    `note` stays with us: the other client never sees it, and neither side
    is told who the other is. We send the step as `order.statusChanged`.

    Without an objection, the number moves at the port-out's `scheduledFor`.

    Once `respondBy` has passed, or on a port-out from another carrier, which
    our team works, or on a port-in, it is a 409 with the reason.

    Args:
        reference (str):
        idempotency_key (str | Unset):
        body (ObjectToPortOutBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ObjectToPortOutResponse200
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
    body: ObjectToPortOutBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | ObjectToPortOutResponse200]:
    """ Object to a Port-Out to Another Check Networks Client

     >**Required Scope(s):** voice:update

    Objects to one of your numbers moving to another Check Networks client.
    Such a port-out is processed in-house, so no staff member answers it for
    you: you have one business day, on your account's calendar, until its
    `respondBy`. We send `port.objectionWindowOpened` when it opens.

    Object only on the standard grounds, by `code`:

    - `001`: Number Not Found.
    - `003`: Inactive Service.
    - `004`: Disconnected Service.
    - `005`: Complex Service.

    The port-out moves to `rejected` with the code, the other client's port
    is rejected with the code's words, and the number stays with you. Your
    `note` stays with us: the other client never sees it, and neither side
    is told who the other is. We send the step as `order.statusChanged`.

    Without an objection, the number moves at the port-out's `scheduledFor`.

    Once `respondBy` has passed, or on a port-out from another carrier, which
    our team works, or on a port-in, it is a 409 with the reason.

    Args:
        reference (str):
        idempotency_key (str | Unset):
        body (ObjectToPortOutBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ObjectToPortOutResponse200]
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
    body: ObjectToPortOutBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | ObjectToPortOutResponse200 | None:
    """ Object to a Port-Out to Another Check Networks Client

     >**Required Scope(s):** voice:update

    Objects to one of your numbers moving to another Check Networks client.
    Such a port-out is processed in-house, so no staff member answers it for
    you: you have one business day, on your account's calendar, until its
    `respondBy`. We send `port.objectionWindowOpened` when it opens.

    Object only on the standard grounds, by `code`:

    - `001`: Number Not Found.
    - `003`: Inactive Service.
    - `004`: Disconnected Service.
    - `005`: Complex Service.

    The port-out moves to `rejected` with the code, the other client's port
    is rejected with the code's words, and the number stays with you. Your
    `note` stays with us: the other client never sees it, and neither side
    is told who the other is. We send the step as `order.statusChanged`.

    Without an objection, the number moves at the port-out's `scheduledFor`.

    Once `respondBy` has passed, or on a port-out from another carrier, which
    our team works, or on a port-in, it is a 409 with the reason.

    Args:
        reference (str):
        idempotency_key (str | Unset):
        body (ObjectToPortOutBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ObjectToPortOutResponse200
     """


    return (await asyncio_detailed(
        reference=reference,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
