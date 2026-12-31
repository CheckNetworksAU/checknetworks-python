from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.put_data_router_template_body import PutDataRouterTemplateBody
from ...models.put_data_router_template_response_200 import PutDataRouterTemplateResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    model_id: UUID,
    *,
    body: PutDataRouterTemplateBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/data/router-templates/{model_id}".format(model_id=quote(str(model_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PutDataRouterTemplateResponse200 | None:
    if response.status_code == 200:
        response_200 = PutDataRouterTemplateResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PutDataRouterTemplateResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    model_id: UUID,
    *,
    client: AuthenticatedClient,
    body: PutDataRouterTemplateBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PutDataRouterTemplateResponse200]:
    """ Save a Router Template

     Saves your template for one router model. Send every setting.

    A change to the security or the network reaches each of your managed
    routers of the model when it next reports, and devices in the premises
    reconnect. `routersChanged` says how many. A new `wifiNamePrefix` renames
    no router: it is used for services added later, and for later name
    changes.

    Args:
        model_id (UUID):
        idempotency_key (str | Unset):
        body (PutDataRouterTemplateBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PutDataRouterTemplateResponse200]
     """


    kwargs = _get_kwargs(
        model_id=model_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    model_id: UUID,
    *,
    client: AuthenticatedClient,
    body: PutDataRouterTemplateBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PutDataRouterTemplateResponse200 | None:
    """ Save a Router Template

     Saves your template for one router model. Send every setting.

    A change to the security or the network reaches each of your managed
    routers of the model when it next reports, and devices in the premises
    reconnect. `routersChanged` says how many. A new `wifiNamePrefix` renames
    no router: it is used for services added later, and for later name
    changes.

    Args:
        model_id (UUID):
        idempotency_key (str | Unset):
        body (PutDataRouterTemplateBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PutDataRouterTemplateResponse200
     """


    return sync_detailed(
        model_id=model_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    model_id: UUID,
    *,
    client: AuthenticatedClient,
    body: PutDataRouterTemplateBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PutDataRouterTemplateResponse200]:
    """ Save a Router Template

     Saves your template for one router model. Send every setting.

    A change to the security or the network reaches each of your managed
    routers of the model when it next reports, and devices in the premises
    reconnect. `routersChanged` says how many. A new `wifiNamePrefix` renames
    no router: it is used for services added later, and for later name
    changes.

    Args:
        model_id (UUID):
        idempotency_key (str | Unset):
        body (PutDataRouterTemplateBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PutDataRouterTemplateResponse200]
     """


    kwargs = _get_kwargs(
        model_id=model_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    model_id: UUID,
    *,
    client: AuthenticatedClient,
    body: PutDataRouterTemplateBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PutDataRouterTemplateResponse200 | None:
    """ Save a Router Template

     Saves your template for one router model. Send every setting.

    A change to the security or the network reaches each of your managed
    routers of the model when it next reports, and devices in the premises
    reconnect. `routersChanged` says how many. A new `wifiNamePrefix` renames
    no router: it is used for services added later, and for later name
    changes.

    Args:
        model_id (UUID):
        idempotency_key (str | Unset):
        body (PutDataRouterTemplateBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PutDataRouterTemplateResponse200
     """


    return (await asyncio_detailed(
        model_id=model_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
