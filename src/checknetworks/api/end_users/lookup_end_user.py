from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.lookup_end_user_body import LookupEndUserBody
from ...models.lookup_end_user_response_200 import LookupEndUserResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: LookupEndUserBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/lookup",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | LookupEndUserResponse200 | None:
    if response.status_code == 200:
        response_200 = LookupEndUserResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | LookupEndUserResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: LookupEndUserBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | LookupEndUserResponse200]:
    """ Find an End User by Identity Details

     >**Required Scope(s):** end-users:read

    Limit: 20 per minute for the key.

    Finds the one end user a caller is, from the details the caller gives
    you, such as a name, an email and a mobile. It suits a front desk or
    phone tool that needs to find one caller without listing everyone.

    It answers only when **at least three** of the details you send match
    the same end user exactly. The name counts as one. It ignores case and
    spacing. It compares a phone number in one format, so 0400 000 001 and
    +61 400 000 001 are the same. It compares an ABN by its digits.

    Every miss answers the same `404`. That covers too few details, a wrong
    detail, no end user, and more than one end user. The call cannot tell you
    which detail was wrong.

    - It is a POST, so the details never appear in a URL or a log.
    - We audit each call with the names of the details sent, never their
      values, and whether it matched.
    - The answer carries no contact details. It is the same for an end
      user whose contacts a family violence safety record withholds.
    - For such an end user, their email, phone and service address never
      count as a match. A lookup that needs one of them answers the same
      `404` as for no end user. Their name and ABN alone are too few.

    Args:
        idempotency_key (str | Unset):
        body (LookupEndUserBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | LookupEndUserResponse200]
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
    body: LookupEndUserBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | LookupEndUserResponse200 | None:
    """ Find an End User by Identity Details

     >**Required Scope(s):** end-users:read

    Limit: 20 per minute for the key.

    Finds the one end user a caller is, from the details the caller gives
    you, such as a name, an email and a mobile. It suits a front desk or
    phone tool that needs to find one caller without listing everyone.

    It answers only when **at least three** of the details you send match
    the same end user exactly. The name counts as one. It ignores case and
    spacing. It compares a phone number in one format, so 0400 000 001 and
    +61 400 000 001 are the same. It compares an ABN by its digits.

    Every miss answers the same `404`. That covers too few details, a wrong
    detail, no end user, and more than one end user. The call cannot tell you
    which detail was wrong.

    - It is a POST, so the details never appear in a URL or a log.
    - We audit each call with the names of the details sent, never their
      values, and whether it matched.
    - The answer carries no contact details. It is the same for an end
      user whose contacts a family violence safety record withholds.
    - For such an end user, their email, phone and service address never
      count as a match. A lookup that needs one of them answers the same
      `404` as for no end user. Their name and ABN alone are too few.

    Args:
        idempotency_key (str | Unset):
        body (LookupEndUserBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | LookupEndUserResponse200
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: LookupEndUserBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | LookupEndUserResponse200]:
    """ Find an End User by Identity Details

     >**Required Scope(s):** end-users:read

    Limit: 20 per minute for the key.

    Finds the one end user a caller is, from the details the caller gives
    you, such as a name, an email and a mobile. It suits a front desk or
    phone tool that needs to find one caller without listing everyone.

    It answers only when **at least three** of the details you send match
    the same end user exactly. The name counts as one. It ignores case and
    spacing. It compares a phone number in one format, so 0400 000 001 and
    +61 400 000 001 are the same. It compares an ABN by its digits.

    Every miss answers the same `404`. That covers too few details, a wrong
    detail, no end user, and more than one end user. The call cannot tell you
    which detail was wrong.

    - It is a POST, so the details never appear in a URL or a log.
    - We audit each call with the names of the details sent, never their
      values, and whether it matched.
    - The answer carries no contact details. It is the same for an end
      user whose contacts a family violence safety record withholds.
    - For such an end user, their email, phone and service address never
      count as a match. A lookup that needs one of them answers the same
      `404` as for no end user. Their name and ABN alone are too few.

    Args:
        idempotency_key (str | Unset):
        body (LookupEndUserBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | LookupEndUserResponse200]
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
    body: LookupEndUserBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | LookupEndUserResponse200 | None:
    """ Find an End User by Identity Details

     >**Required Scope(s):** end-users:read

    Limit: 20 per minute for the key.

    Finds the one end user a caller is, from the details the caller gives
    you, such as a name, an email and a mobile. It suits a front desk or
    phone tool that needs to find one caller without listing everyone.

    It answers only when **at least three** of the details you send match
    the same end user exactly. The name counts as one. It ignores case and
    spacing. It compares a phone number in one format, so 0400 000 001 and
    +61 400 000 001 are the same. It compares an ABN by its digits.

    Every miss answers the same `404`. That covers too few details, a wrong
    detail, no end user, and more than one end user. The call cannot tell you
    which detail was wrong.

    - It is a POST, so the details never appear in a URL or a log.
    - We audit each call with the names of the details sent, never their
      values, and whether it matched.
    - The answer carries no contact details. It is the same for an end
      user whose contacts a family violence safety record withholds.
    - For such an end user, their email, phone and service address never
      count as a match. A lookup that needs one of them answers the same
      `404` as for no end user. Their name and ABN alone are too few.

    Args:
        idempotency_key (str | Unset):
        body (LookupEndUserBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | LookupEndUserResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
