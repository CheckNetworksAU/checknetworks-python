from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.data_provisioning_result import DataProvisioningResult
from ...models.error import Error
from ...models.post_data_provisioning_pppoe_body import PostDataProvisioningPppoeBody
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: PostDataProvisioningPppoeBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/data/provisioning/pppoe",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> DataProvisioningResult | Error | None:
    if response.status_code == 200:
        response_200 = DataProvisioningResult.from_dict(response.json())



        return response_200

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

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[DataProvisioningResult | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PostDataProvisioningPppoeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[DataProvisioningResult | Error]:
    """ Provision an Order as PPPoE

     >**Required Scope(s):** data:update

    The simplified provisioning step for a PPPoE Layer 3 service. Call it
    after placing the order; only the IP preferences are needed —
    everything else is derived from the order.

    PPPoE logins live in your account's realm, so they cannot collide with
    another provider's: the username is always `<name>@<your realm>`. Your
    realm is set up by Check Networks — PPPoE cannot be provisioned until it
    is in place.

    Choose a login by supplying `username` and `password`, or leave both out
    and one is created with the service: the carrier's service ID as the name
    and a generated password. Either way the username appears on the Radius
    User Status endpoint and the password via the dedicated RADIUS Password
    endpoint.

    A chosen login can only be set once the carrier has accepted the order
    and the service exists — the login belongs to the service.

    **A service is not built until you ask.** Completing at the carrier does
    not provision anything by itself — if no provisioning step is called for an
    order, the service never goes live.

    Accepted until the service is built; after that, changes require a
    Modify Order.

    Args:
        idempotency_key (str | Unset):
        body (PostDataProvisioningPppoeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataProvisioningResult | Error]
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
    body: PostDataProvisioningPppoeBody,
    idempotency_key: str | Unset = UNSET,

) -> DataProvisioningResult | Error | None:
    """ Provision an Order as PPPoE

     >**Required Scope(s):** data:update

    The simplified provisioning step for a PPPoE Layer 3 service. Call it
    after placing the order; only the IP preferences are needed —
    everything else is derived from the order.

    PPPoE logins live in your account's realm, so they cannot collide with
    another provider's: the username is always `<name>@<your realm>`. Your
    realm is set up by Check Networks — PPPoE cannot be provisioned until it
    is in place.

    Choose a login by supplying `username` and `password`, or leave both out
    and one is created with the service: the carrier's service ID as the name
    and a generated password. Either way the username appears on the Radius
    User Status endpoint and the password via the dedicated RADIUS Password
    endpoint.

    A chosen login can only be set once the carrier has accepted the order
    and the service exists — the login belongs to the service.

    **A service is not built until you ask.** Completing at the carrier does
    not provision anything by itself — if no provisioning step is called for an
    order, the service never goes live.

    Accepted until the service is built; after that, changes require a
    Modify Order.

    Args:
        idempotency_key (str | Unset):
        body (PostDataProvisioningPppoeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataProvisioningResult | Error
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PostDataProvisioningPppoeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[DataProvisioningResult | Error]:
    """ Provision an Order as PPPoE

     >**Required Scope(s):** data:update

    The simplified provisioning step for a PPPoE Layer 3 service. Call it
    after placing the order; only the IP preferences are needed —
    everything else is derived from the order.

    PPPoE logins live in your account's realm, so they cannot collide with
    another provider's: the username is always `<name>@<your realm>`. Your
    realm is set up by Check Networks — PPPoE cannot be provisioned until it
    is in place.

    Choose a login by supplying `username` and `password`, or leave both out
    and one is created with the service: the carrier's service ID as the name
    and a generated password. Either way the username appears on the Radius
    User Status endpoint and the password via the dedicated RADIUS Password
    endpoint.

    A chosen login can only be set once the carrier has accepted the order
    and the service exists — the login belongs to the service.

    **A service is not built until you ask.** Completing at the carrier does
    not provision anything by itself — if no provisioning step is called for an
    order, the service never goes live.

    Accepted until the service is built; after that, changes require a
    Modify Order.

    Args:
        idempotency_key (str | Unset):
        body (PostDataProvisioningPppoeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataProvisioningResult | Error]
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
    body: PostDataProvisioningPppoeBody,
    idempotency_key: str | Unset = UNSET,

) -> DataProvisioningResult | Error | None:
    """ Provision an Order as PPPoE

     >**Required Scope(s):** data:update

    The simplified provisioning step for a PPPoE Layer 3 service. Call it
    after placing the order; only the IP preferences are needed —
    everything else is derived from the order.

    PPPoE logins live in your account's realm, so they cannot collide with
    another provider's: the username is always `<name>@<your realm>`. Your
    realm is set up by Check Networks — PPPoE cannot be provisioned until it
    is in place.

    Choose a login by supplying `username` and `password`, or leave both out
    and one is created with the service: the carrier's service ID as the name
    and a generated password. Either way the username appears on the Radius
    User Status endpoint and the password via the dedicated RADIUS Password
    endpoint.

    A chosen login can only be set once the carrier has accepted the order
    and the service exists — the login belongs to the service.

    **A service is not built until you ask.** Completing at the carrier does
    not provision anything by itself — if no provisioning step is called for an
    order, the service never goes live.

    Accepted until the service is built; after that, changes require a
    Modify Order.

    Args:
        idempotency_key (str | Unset):
        body (PostDataProvisioningPppoeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataProvisioningResult | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
