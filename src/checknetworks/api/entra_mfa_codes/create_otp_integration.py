from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_otp_integration_body import CreateOtpIntegrationBody
from ...models.create_otp_integration_response_201 import CreateOtpIntegrationResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: CreateOtpIntegrationBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/otp-integrations",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateOtpIntegrationResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreateOtpIntegrationResponse201.from_dict(response.json())



        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateOtpIntegrationResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateOtpIntegrationBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateOtpIntegrationResponse201 | Error]:
    """ Set Up an Entra MFA Integration

     >**Required Scope(s):** otp-integrations:write

    Sets up an integration for one Entra tenant, for your account or one of
    your end users. It is active at once, and sends codes once it has a
    token: issue one with `POST /otp-integrations/{integrationId}/token`.

    A tenant has at most one integration that is not closed: another is a
    `422` on `tenantId`. Its codes go to Australian numbers only until our
    team adds countries to `allowedCountries`, which a body cannot send.

    A key for one end user sets up integrations for that end user. Naming
    another end user is a `422`.

    Args:
        idempotency_key (str | Unset):
        body (CreateOtpIntegrationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateOtpIntegrationResponse201 | Error]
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
    body: CreateOtpIntegrationBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateOtpIntegrationResponse201 | Error | None:
    """ Set Up an Entra MFA Integration

     >**Required Scope(s):** otp-integrations:write

    Sets up an integration for one Entra tenant, for your account or one of
    your end users. It is active at once, and sends codes once it has a
    token: issue one with `POST /otp-integrations/{integrationId}/token`.

    A tenant has at most one integration that is not closed: another is a
    `422` on `tenantId`. Its codes go to Australian numbers only until our
    team adds countries to `allowedCountries`, which a body cannot send.

    A key for one end user sets up integrations for that end user. Naming
    another end user is a `422`.

    Args:
        idempotency_key (str | Unset):
        body (CreateOtpIntegrationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateOtpIntegrationResponse201 | Error
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateOtpIntegrationBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateOtpIntegrationResponse201 | Error]:
    """ Set Up an Entra MFA Integration

     >**Required Scope(s):** otp-integrations:write

    Sets up an integration for one Entra tenant, for your account or one of
    your end users. It is active at once, and sends codes once it has a
    token: issue one with `POST /otp-integrations/{integrationId}/token`.

    A tenant has at most one integration that is not closed: another is a
    `422` on `tenantId`. Its codes go to Australian numbers only until our
    team adds countries to `allowedCountries`, which a body cannot send.

    A key for one end user sets up integrations for that end user. Naming
    another end user is a `422`.

    Args:
        idempotency_key (str | Unset):
        body (CreateOtpIntegrationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateOtpIntegrationResponse201 | Error]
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
    body: CreateOtpIntegrationBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateOtpIntegrationResponse201 | Error | None:
    """ Set Up an Entra MFA Integration

     >**Required Scope(s):** otp-integrations:write

    Sets up an integration for one Entra tenant, for your account or one of
    your end users. It is active at once, and sends codes once it has a
    token: issue one with `POST /otp-integrations/{integrationId}/token`.

    A tenant has at most one integration that is not closed: another is a
    `422` on `tenantId`. Its codes go to Australian numbers only until our
    team adds countries to `allowedCountries`, which a body cannot send.

    A key for one end user sets up integrations for that end user. Naming
    another end user is a `422`.

    Args:
        idempotency_key (str | Unset):
        body (CreateOtpIntegrationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateOtpIntegrationResponse201 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
