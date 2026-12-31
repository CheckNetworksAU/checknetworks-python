from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_voice_application_body import UpdateVoiceApplicationBody
from ...models.update_voice_application_response_200 import UpdateVoiceApplicationResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    application_id: str,
    *,
    body: UpdateVoiceApplicationBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/voice/applications/{application_id}".format(application_id=quote(str(application_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UpdateVoiceApplicationResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateVoiceApplicationResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | UpdateVoiceApplicationResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    application_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateVoiceApplicationBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateVoiceApplicationResponse200]:
    """ Change a Voice API Application

     >**Required Scope(s):** voice:update

    Changes any of the application's settings, alone or together. A field you
    leave out is unchanged. When one is refused, nothing changes.

    A new `eventUrl` takes the events still waiting to be sent too. A change
    to the stream settings applies to the next stream.

    `maxCalls` is set by Check Networks, so sending it is a `422`. A request
    that sends none of the fields below is a `422`.

    Args:
        application_id (str):
        idempotency_key (str | Unset):
        body (UpdateVoiceApplicationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateVoiceApplicationResponse200]
     """


    kwargs = _get_kwargs(
        application_id=application_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    application_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateVoiceApplicationBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateVoiceApplicationResponse200 | None:
    """ Change a Voice API Application

     >**Required Scope(s):** voice:update

    Changes any of the application's settings, alone or together. A field you
    leave out is unchanged. When one is refused, nothing changes.

    A new `eventUrl` takes the events still waiting to be sent too. A change
    to the stream settings applies to the next stream.

    `maxCalls` is set by Check Networks, so sending it is a `422`. A request
    that sends none of the fields below is a `422`.

    Args:
        application_id (str):
        idempotency_key (str | Unset):
        body (UpdateVoiceApplicationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateVoiceApplicationResponse200
     """


    return sync_detailed(
        application_id=application_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    application_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateVoiceApplicationBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateVoiceApplicationResponse200]:
    """ Change a Voice API Application

     >**Required Scope(s):** voice:update

    Changes any of the application's settings, alone or together. A field you
    leave out is unchanged. When one is refused, nothing changes.

    A new `eventUrl` takes the events still waiting to be sent too. A change
    to the stream settings applies to the next stream.

    `maxCalls` is set by Check Networks, so sending it is a `422`. A request
    that sends none of the fields below is a `422`.

    Args:
        application_id (str):
        idempotency_key (str | Unset):
        body (UpdateVoiceApplicationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateVoiceApplicationResponse200]
     """


    kwargs = _get_kwargs(
        application_id=application_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    application_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateVoiceApplicationBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateVoiceApplicationResponse200 | None:
    """ Change a Voice API Application

     >**Required Scope(s):** voice:update

    Changes any of the application's settings, alone or together. A field you
    leave out is unchanged. When one is refused, nothing changes.

    A new `eventUrl` takes the events still waiting to be sent too. A change
    to the stream settings applies to the next stream.

    `maxCalls` is set by Check Networks, so sending it is a `422`. A request
    that sends none of the fields below is a `422`.

    Args:
        application_id (str):
        idempotency_key (str | Unset):
        body (UpdateVoiceApplicationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateVoiceApplicationResponse200
     """


    return (await asyncio_detailed(
        application_id=application_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
