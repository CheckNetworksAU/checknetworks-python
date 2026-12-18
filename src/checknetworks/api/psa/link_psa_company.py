from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.link_psa_company_body import LinkPsaCompanyBody
from ...models.link_psa_company_response_200 import LinkPsaCompanyResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    end_user: str,
    *,
    body: LinkPsaCompanyBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/end-users/{end_user}/psa-company".format(end_user=quote(str(end_user), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | LinkPsaCompanyResponse200 | None:
    if response.status_code == 200:
        response_200 = LinkPsaCompanyResponse200.from_dict(response.json())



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

    if response.status_code == 501:
        response_501 = Error.from_dict(response.json())



        return response_501

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | LinkPsaCompanyResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    end_user: str,
    *,
    client: AuthenticatedClient,
    body: LinkPsaCompanyBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | LinkPsaCompanyResponse200]:
    """ Link PSA Company

     >**Required Scope(s):** integrations:update

    Links an end user to a company in your PSA. From the next bill run, what
    we bill them goes to it. While your PSA bills (see Set Who Bills), the
    bill run's charges are sent for your PSA to invoice, and we issue them
    no invoice of ours. While we bill, your PSA gets a copy of each invoice
    and credit note we issue.

    A company your PSA does not have, or one linked to another end user,
    answers `422`. It answers `409` while no PSA is connected.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (LinkPsaCompanyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | LinkPsaCompanyResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    *,
    client: AuthenticatedClient,
    body: LinkPsaCompanyBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | LinkPsaCompanyResponse200 | None:
    """ Link PSA Company

     >**Required Scope(s):** integrations:update

    Links an end user to a company in your PSA. From the next bill run, what
    we bill them goes to it. While your PSA bills (see Set Who Bills), the
    bill run's charges are sent for your PSA to invoice, and we issue them
    no invoice of ours. While we bill, your PSA gets a copy of each invoice
    and credit note we issue.

    A company your PSA does not have, or one linked to another end user,
    answers `422`. It answers `409` while no PSA is connected.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (LinkPsaCompanyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | LinkPsaCompanyResponse200
     """


    return sync_detailed(
        end_user=end_user,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    *,
    client: AuthenticatedClient,
    body: LinkPsaCompanyBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | LinkPsaCompanyResponse200]:
    """ Link PSA Company

     >**Required Scope(s):** integrations:update

    Links an end user to a company in your PSA. From the next bill run, what
    we bill them goes to it. While your PSA bills (see Set Who Bills), the
    bill run's charges are sent for your PSA to invoice, and we issue them
    no invoice of ours. While we bill, your PSA gets a copy of each invoice
    and credit note we issue.

    A company your PSA does not have, or one linked to another end user,
    answers `422`. It answers `409` while no PSA is connected.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (LinkPsaCompanyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | LinkPsaCompanyResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    *,
    client: AuthenticatedClient,
    body: LinkPsaCompanyBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | LinkPsaCompanyResponse200 | None:
    """ Link PSA Company

     >**Required Scope(s):** integrations:update

    Links an end user to a company in your PSA. From the next bill run, what
    we bill them goes to it. While your PSA bills (see Set Who Bills), the
    bill run's charges are sent for your PSA to invoice, and we issue them
    no invoice of ours. While we bill, your PSA gets a copy of each invoice
    and credit note we issue.

    A company your PSA does not have, or one linked to another end user,
    answers `422`. It answers `409` while no PSA is connected.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (LinkPsaCompanyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | LinkPsaCompanyResponse200
     """


    return (await asyncio_detailed(
        end_user=end_user,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
