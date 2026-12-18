from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_data_services_assign_body import PostDataServicesAssignBody
from ...models.post_data_services_assign_response_200 import PostDataServicesAssignResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: PostDataServicesAssignBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/data/services/assign",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostDataServicesAssignResponse200 | None:
    if response.status_code == 200:
        response_200 = PostDataServicesAssignResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostDataServicesAssignResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PostDataServicesAssignBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostDataServicesAssignResponse200]:
    """ Assign Services to an End User

     Links up to 100 of your data services to one end user in one call. Send
    `endUser: null` to unlink them all. This is the portal's bulk **Assign
    to End User** on the Data Services list. It follows the same rule and
    makes the same audit entry for each service changed. The link is local.
    It shows the service in the end user's portal and puts its charges and
    usage on their bill. Nothing changes at the carrier.

    Each service is answered on its own, in the order you sent them.

    - `assigned`: now linked as asked (to the end user, or to none).
    - `unchanged`: it already was.
    - `notFound`: no service of yours has that reference. Another account's
      service is `notFound` too.

    One unknown reference does not stop the rest. An end user that is not
    yours, or is archived, refuses the whole call with a 422 and changes
    nothing.

    The `Idempotency-Key` is required, as on the other bulk writes. A retry
    with the same key answers as the first call did.

    Args:
        idempotency_key (str | Unset):
        body (PostDataServicesAssignBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostDataServicesAssignResponse200]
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
    body: PostDataServicesAssignBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostDataServicesAssignResponse200 | None:
    """ Assign Services to an End User

     Links up to 100 of your data services to one end user in one call. Send
    `endUser: null` to unlink them all. This is the portal's bulk **Assign
    to End User** on the Data Services list. It follows the same rule and
    makes the same audit entry for each service changed. The link is local.
    It shows the service in the end user's portal and puts its charges and
    usage on their bill. Nothing changes at the carrier.

    Each service is answered on its own, in the order you sent them.

    - `assigned`: now linked as asked (to the end user, or to none).
    - `unchanged`: it already was.
    - `notFound`: no service of yours has that reference. Another account's
      service is `notFound` too.

    One unknown reference does not stop the rest. An end user that is not
    yours, or is archived, refuses the whole call with a 422 and changes
    nothing.

    The `Idempotency-Key` is required, as on the other bulk writes. A retry
    with the same key answers as the first call did.

    Args:
        idempotency_key (str | Unset):
        body (PostDataServicesAssignBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostDataServicesAssignResponse200
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PostDataServicesAssignBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostDataServicesAssignResponse200]:
    """ Assign Services to an End User

     Links up to 100 of your data services to one end user in one call. Send
    `endUser: null` to unlink them all. This is the portal's bulk **Assign
    to End User** on the Data Services list. It follows the same rule and
    makes the same audit entry for each service changed. The link is local.
    It shows the service in the end user's portal and puts its charges and
    usage on their bill. Nothing changes at the carrier.

    Each service is answered on its own, in the order you sent them.

    - `assigned`: now linked as asked (to the end user, or to none).
    - `unchanged`: it already was.
    - `notFound`: no service of yours has that reference. Another account's
      service is `notFound` too.

    One unknown reference does not stop the rest. An end user that is not
    yours, or is archived, refuses the whole call with a 422 and changes
    nothing.

    The `Idempotency-Key` is required, as on the other bulk writes. A retry
    with the same key answers as the first call did.

    Args:
        idempotency_key (str | Unset):
        body (PostDataServicesAssignBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostDataServicesAssignResponse200]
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
    body: PostDataServicesAssignBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostDataServicesAssignResponse200 | None:
    """ Assign Services to an End User

     Links up to 100 of your data services to one end user in one call. Send
    `endUser: null` to unlink them all. This is the portal's bulk **Assign
    to End User** on the Data Services list. It follows the same rule and
    makes the same audit entry for each service changed. The link is local.
    It shows the service in the end user's portal and puts its charges and
    usage on their bill. Nothing changes at the carrier.

    Each service is answered on its own, in the order you sent them.

    - `assigned`: now linked as asked (to the end user, or to none).
    - `unchanged`: it already was.
    - `notFound`: no service of yours has that reference. Another account's
      service is `notFound` too.

    One unknown reference does not stop the rest. An end user that is not
    yours, or is archived, refuses the whole call with a 422 and changes
    nothing.

    The `Idempotency-Key` is required, as on the other bulk writes. A retry
    with the same key answers as the first call did.

    Args:
        idempotency_key (str | Unset):
        body (PostDataServicesAssignBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostDataServicesAssignResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
