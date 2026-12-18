from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.reveal_residential_line_credential_response_200 import RevealResidentialLineCredentialResponse200
from typing import cast



def _get_kwargs(
    username: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/residential-lines/{username}/credential".format(username=quote(str(username), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | RevealResidentialLineCredentialResponse200 | None:
    if response.status_code == 200:
        response_200 = RevealResidentialLineCredentialResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | RevealResidentialLineCredentialResponse200]:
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

) -> Response[Error | RevealResidentialLineCredentialResponse200]:
    """ Reveal Residential Line SIP Password

     >**Required Scope(s):** secrets:read

    Returns a line's current SIP username and password, as Reveal Password on
    the portal's line page does. Use it to set up an ATA or phone on an
    existing line without rotating its password.

    Reading a secret has its own scope. `voice:read` does not reveal it. We
    record each reveal in the line's history with the API key that read it,
    as we do for a reveal in the portal. We never record the password itself.

    A cancelled line answers 404. So does a line whose password cannot be
    read back. Rotate it to get a new one.

    Args:
        username (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RevealResidentialLineCredentialResponse200]
     """


    kwargs = _get_kwargs(
        username=username,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    username: str,
    *,
    client: AuthenticatedClient,

) -> Error | RevealResidentialLineCredentialResponse200 | None:
    """ Reveal Residential Line SIP Password

     >**Required Scope(s):** secrets:read

    Returns a line's current SIP username and password, as Reveal Password on
    the portal's line page does. Use it to set up an ATA or phone on an
    existing line without rotating its password.

    Reading a secret has its own scope. `voice:read` does not reveal it. We
    record each reveal in the line's history with the API key that read it,
    as we do for a reveal in the portal. We never record the password itself.

    A cancelled line answers 404. So does a line whose password cannot be
    read back. Rotate it to get a new one.

    Args:
        username (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RevealResidentialLineCredentialResponse200
     """


    return sync_detailed(
        username=username,
client=client,

    ).parsed

async def asyncio_detailed(
    username: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | RevealResidentialLineCredentialResponse200]:
    """ Reveal Residential Line SIP Password

     >**Required Scope(s):** secrets:read

    Returns a line's current SIP username and password, as Reveal Password on
    the portal's line page does. Use it to set up an ATA or phone on an
    existing line without rotating its password.

    Reading a secret has its own scope. `voice:read` does not reveal it. We
    record each reveal in the line's history with the API key that read it,
    as we do for a reveal in the portal. We never record the password itself.

    A cancelled line answers 404. So does a line whose password cannot be
    read back. Rotate it to get a new one.

    Args:
        username (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RevealResidentialLineCredentialResponse200]
     """


    kwargs = _get_kwargs(
        username=username,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    username: str,
    *,
    client: AuthenticatedClient,

) -> Error | RevealResidentialLineCredentialResponse200 | None:
    """ Reveal Residential Line SIP Password

     >**Required Scope(s):** secrets:read

    Returns a line's current SIP username and password, as Reveal Password on
    the portal's line page does. Use it to set up an ATA or phone on an
    existing line without rotating its password.

    Reading a secret has its own scope. `voice:read` does not reveal it. We
    record each reveal in the line's history with the API key that read it,
    as we do for a reveal in the portal. We never record the password itself.

    A cancelled line answers 404. So does a line whose password cannot be
    read back. Rotate it to get a new one.

    Args:
        username (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RevealResidentialLineCredentialResponse200
     """


    return (await asyncio_detailed(
        username=username,
client=client,

    )).parsed
