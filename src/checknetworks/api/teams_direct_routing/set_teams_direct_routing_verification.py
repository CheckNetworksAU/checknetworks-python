from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.set_teams_direct_routing_verification_body import SetTeamsDirectRoutingVerificationBody
from ...models.set_teams_direct_routing_verification_response_200 import SetTeamsDirectRoutingVerificationResponse200
from ...models.set_teams_direct_routing_verification_site import check_set_teams_direct_routing_verification_site
from ...models.set_teams_direct_routing_verification_site import SetTeamsDirectRoutingVerificationSite
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    label: str,
    site: SetTeamsDirectRoutingVerificationSite,
    *,
    body: SetTeamsDirectRoutingVerificationBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/teams-direct-routing/{label}/verification/{site}".format(label=quote(str(label), safe=""),site=quote(str(site), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SetTeamsDirectRoutingVerificationResponse200 | None:
    if response.status_code == 200:
        response_200 = SetTeamsDirectRoutingVerificationResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | SetTeamsDirectRoutingVerificationResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    label: str,
    site: SetTeamsDirectRoutingVerificationSite,
    *,
    client: AuthenticatedClient,
    body: SetTeamsDirectRoutingVerificationBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SetTeamsDirectRoutingVerificationResponse200]:
    """ Set a Teams Domain's TXT Value

     >**Required Scope(s):** voice:update

    Sets, or replaces, the TXT value that verifies the site's domain in
    Microsoft 365. When you add the domain, Microsoft 365 shows a TXT record
    to create, such as `MS=ms12345678`: send its value here. We publish it in
    DNS shortly after. The answer's `sites[].verification.state` is
    `pending` until it is live, then `published`. Then verify the domain in
    Microsoft 365.

    A service we have cancelled answers 422.

    Args:
        label (str):
        site (SetTeamsDirectRoutingVerificationSite):
        idempotency_key (str | Unset):
        body (SetTeamsDirectRoutingVerificationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetTeamsDirectRoutingVerificationResponse200]
     """


    kwargs = _get_kwargs(
        label=label,
site=site,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    label: str,
    site: SetTeamsDirectRoutingVerificationSite,
    *,
    client: AuthenticatedClient,
    body: SetTeamsDirectRoutingVerificationBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | SetTeamsDirectRoutingVerificationResponse200 | None:
    """ Set a Teams Domain's TXT Value

     >**Required Scope(s):** voice:update

    Sets, or replaces, the TXT value that verifies the site's domain in
    Microsoft 365. When you add the domain, Microsoft 365 shows a TXT record
    to create, such as `MS=ms12345678`: send its value here. We publish it in
    DNS shortly after. The answer's `sites[].verification.state` is
    `pending` until it is live, then `published`. Then verify the domain in
    Microsoft 365.

    A service we have cancelled answers 422.

    Args:
        label (str):
        site (SetTeamsDirectRoutingVerificationSite):
        idempotency_key (str | Unset):
        body (SetTeamsDirectRoutingVerificationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetTeamsDirectRoutingVerificationResponse200
     """


    return sync_detailed(
        label=label,
site=site,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    label: str,
    site: SetTeamsDirectRoutingVerificationSite,
    *,
    client: AuthenticatedClient,
    body: SetTeamsDirectRoutingVerificationBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SetTeamsDirectRoutingVerificationResponse200]:
    """ Set a Teams Domain's TXT Value

     >**Required Scope(s):** voice:update

    Sets, or replaces, the TXT value that verifies the site's domain in
    Microsoft 365. When you add the domain, Microsoft 365 shows a TXT record
    to create, such as `MS=ms12345678`: send its value here. We publish it in
    DNS shortly after. The answer's `sites[].verification.state` is
    `pending` until it is live, then `published`. Then verify the domain in
    Microsoft 365.

    A service we have cancelled answers 422.

    Args:
        label (str):
        site (SetTeamsDirectRoutingVerificationSite):
        idempotency_key (str | Unset):
        body (SetTeamsDirectRoutingVerificationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetTeamsDirectRoutingVerificationResponse200]
     """


    kwargs = _get_kwargs(
        label=label,
site=site,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    label: str,
    site: SetTeamsDirectRoutingVerificationSite,
    *,
    client: AuthenticatedClient,
    body: SetTeamsDirectRoutingVerificationBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | SetTeamsDirectRoutingVerificationResponse200 | None:
    """ Set a Teams Domain's TXT Value

     >**Required Scope(s):** voice:update

    Sets, or replaces, the TXT value that verifies the site's domain in
    Microsoft 365. When you add the domain, Microsoft 365 shows a TXT record
    to create, such as `MS=ms12345678`: send its value here. We publish it in
    DNS shortly after. The answer's `sites[].verification.state` is
    `pending` until it is live, then `published`. Then verify the domain in
    Microsoft 365.

    A service we have cancelled answers 422.

    Args:
        label (str):
        site (SetTeamsDirectRoutingVerificationSite):
        idempotency_key (str | Unset):
        body (SetTeamsDirectRoutingVerificationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetTeamsDirectRoutingVerificationResponse200
     """


    return (await asyncio_detailed(
        label=label,
site=site,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
