from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.residential_line_voicemail import ResidentialLineVoicemail
from ...models.update_residential_line_voicemail_response_200 import UpdateResidentialLineVoicemailResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    username: str,
    *,
    body: ResidentialLineVoicemail,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/residential-lines/{username}/voicemail".format(username=quote(str(username), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UpdateResidentialLineVoicemailResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateResidentialLineVoicemailResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | UpdateResidentialLineVoicemailResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    username: str,
    *,
    client: AuthenticatedClient,
    body: ResidentialLineVoicemail,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateResidentialLineVoicemailResponse200]:
    """ Update a Residential Line's Voicemail

     >**Required Scope(s):** voice:update

    Turns the mailbox on or off and sets where messages are emailed. A field
    you leave out keeps its value. Send `email: null` to stop emailing. You
    cannot set the PIN here. Sending `pin` is a 422.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (ResidentialLineVoicemail): A residential line's mailbox. The PIN is the end user's
            own, set in the end-user portal or by phone, and is never read or set here.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateResidentialLineVoicemailResponse200]
     """


    kwargs = _get_kwargs(
        username=username,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    username: str,
    *,
    client: AuthenticatedClient,
    body: ResidentialLineVoicemail,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateResidentialLineVoicemailResponse200 | None:
    """ Update a Residential Line's Voicemail

     >**Required Scope(s):** voice:update

    Turns the mailbox on or off and sets where messages are emailed. A field
    you leave out keeps its value. Send `email: null` to stop emailing. You
    cannot set the PIN here. Sending `pin` is a 422.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (ResidentialLineVoicemail): A residential line's mailbox. The PIN is the end user's
            own, set in the end-user portal or by phone, and is never read or set here.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateResidentialLineVoicemailResponse200
     """


    return sync_detailed(
        username=username,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    username: str,
    *,
    client: AuthenticatedClient,
    body: ResidentialLineVoicemail,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateResidentialLineVoicemailResponse200]:
    """ Update a Residential Line's Voicemail

     >**Required Scope(s):** voice:update

    Turns the mailbox on or off and sets where messages are emailed. A field
    you leave out keeps its value. Send `email: null` to stop emailing. You
    cannot set the PIN here. Sending `pin` is a 422.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (ResidentialLineVoicemail): A residential line's mailbox. The PIN is the end user's
            own, set in the end-user portal or by phone, and is never read or set here.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateResidentialLineVoicemailResponse200]
     """


    kwargs = _get_kwargs(
        username=username,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    username: str,
    *,
    client: AuthenticatedClient,
    body: ResidentialLineVoicemail,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateResidentialLineVoicemailResponse200 | None:
    """ Update a Residential Line's Voicemail

     >**Required Scope(s):** voice:update

    Turns the mailbox on or off and sets where messages are emailed. A field
    you leave out keeps its value. Send `email: null` to stop emailing. You
    cannot set the PIN here. Sending `pin` is a 422.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (ResidentialLineVoicemail): A residential line's mailbox. The PIN is the end user's
            own, set in the end-user portal or by phone, and is never read or set here.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateResidentialLineVoicemailResponse200
     """


    return (await asyncio_detailed(
        username=username,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
