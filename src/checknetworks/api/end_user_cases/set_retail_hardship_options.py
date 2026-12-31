from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.set_retail_hardship_options_body import SetRetailHardshipOptionsBody
from ...models.set_retail_hardship_options_response_200 import SetRetailHardshipOptionsResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    body: SetRetailHardshipOptionsBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    params: dict[str, Any] = {}

    json_brand: str | Unset = UNSET
    if not isinstance(brand, Unset):
        json_brand = str(brand)
    params["brand"] = json_brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/retail/hardship-options",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SetRetailHardshipOptionsResponse200 | None:
    if response.status_code == 200:
        response_200 = SetRetailHardshipOptionsResponse200.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | SetRetailHardshipOptionsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: SetRetailHardshipOptionsBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SetRetailHardshipOptionsResponse200]:
    """ Set Hardship Options

     >**Required Scope(s):** retail-cases:update

    Replaces the assistance you offer. Send at least six options, as s18(1)
    of the Standard requires. They must include `payment_extension` and
    `payment_plan`. Fewer, or a set without either, is a 422. We store them
    in the catalogue's order.

    `contactPhone` and `contactEmail` are the contacts your payment
    reminders give an end user who can't pay. The Standard asks for both.

    `policyUrl` is your own website's page for your payment assistance
    policy. Each bill must give the policy's address, so with no `policyUrl`
    and no policy published on your portal, we hold your end-user bills.

    **Your obligations.** Setting these through the API carries the same
    obligations under the Telecommunications (Financial Hardship) Industry
    Standard 2024 as setting them in the portal. You are responsible for
    meeting them.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (SetRetailHardshipOptionsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetRetailHardshipOptionsResponse200]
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
    body: SetRetailHardshipOptionsBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | SetRetailHardshipOptionsResponse200 | None:
    """ Set Hardship Options

     >**Required Scope(s):** retail-cases:update

    Replaces the assistance you offer. Send at least six options, as s18(1)
    of the Standard requires. They must include `payment_extension` and
    `payment_plan`. Fewer, or a set without either, is a 422. We store them
    in the catalogue's order.

    `contactPhone` and `contactEmail` are the contacts your payment
    reminders give an end user who can't pay. The Standard asks for both.

    `policyUrl` is your own website's page for your payment assistance
    policy. Each bill must give the policy's address, so with no `policyUrl`
    and no policy published on your portal, we hold your end-user bills.

    **Your obligations.** Setting these through the API carries the same
    obligations under the Telecommunications (Financial Hardship) Industry
    Standard 2024 as setting them in the portal. You are responsible for
    meeting them.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (SetRetailHardshipOptionsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetRetailHardshipOptionsResponse200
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
    body: SetRetailHardshipOptionsBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SetRetailHardshipOptionsResponse200]:
    """ Set Hardship Options

     >**Required Scope(s):** retail-cases:update

    Replaces the assistance you offer. Send at least six options, as s18(1)
    of the Standard requires. They must include `payment_extension` and
    `payment_plan`. Fewer, or a set without either, is a 422. We store them
    in the catalogue's order.

    `contactPhone` and `contactEmail` are the contacts your payment
    reminders give an end user who can't pay. The Standard asks for both.

    `policyUrl` is your own website's page for your payment assistance
    policy. Each bill must give the policy's address, so with no `policyUrl`
    and no policy published on your portal, we hold your end-user bills.

    **Your obligations.** Setting these through the API carries the same
    obligations under the Telecommunications (Financial Hardship) Industry
    Standard 2024 as setting them in the portal. You are responsible for
    meeting them.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (SetRetailHardshipOptionsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetRetailHardshipOptionsResponse200]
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
    body: SetRetailHardshipOptionsBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | SetRetailHardshipOptionsResponse200 | None:
    """ Set Hardship Options

     >**Required Scope(s):** retail-cases:update

    Replaces the assistance you offer. Send at least six options, as s18(1)
    of the Standard requires. They must include `payment_extension` and
    `payment_plan`. Fewer, or a set without either, is a 422. We store them
    in the catalogue's order.

    `contactPhone` and `contactEmail` are the contacts your payment
    reminders give an end user who can't pay. The Standard asks for both.

    `policyUrl` is your own website's page for your payment assistance
    policy. Each bill must give the policy's address, so with no `policyUrl`
    and no policy published on your portal, we hold your end-user bills.

    **Your obligations.** Setting these through the API carries the same
    obligations under the Telecommunications (Financial Hardship) Industry
    Standard 2024 as setting them in the portal. You are responsible for
    meeting them.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (SetRetailHardshipOptionsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetRetailHardshipOptionsResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
