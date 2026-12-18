from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_data_poi_utilisation_response_200 import GetDataPoiUtilisationResponse200
from ...types import UNSET, Unset
from typing import cast
import datetime



def _get_kwargs(
    code: str,
    *,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_from_: str | Unset = UNSET
    if not isinstance(from_, Unset):
        json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to: str | Unset = UNSET
    if not isinstance(to, Unset):
        json_to = to.isoformat()
    params["to"] = json_to


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data/pois/{code}/utilisation".format(code=quote(str(code), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetDataPoiUtilisationResponse200 | None:
    if response.status_code == 200:
        response_200 = GetDataPoiUtilisationResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetDataPoiUtilisationResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    code: str,
    *,
    client: AuthenticatedClient,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,

) -> Response[Error | GetDataPoiUtilisationResponse200]:
    """ Get POI Utilisation

     >**Required Scope(s):** data:read

    Returns a POI's utilisation over a window. It is the series the portal's
    Utilisation chart draws, in Mbps. It has the NNI's traffic (every
    supplier link into the POI, summed) and the POI's traffic on its outer
    tag on our BNG. It also has the NNI's planned capacity. Both traffic
    figures cover the whole POI and every customer's traffic. You can use
    them to see whether congestion is ours before you raise a fault.

    The window is the last 24 hours unless you send `from` and `to`. It can
    reach back at most 30 days. Its points are as far apart as the portal's
    chart for that length: 5 minutes up to 24 hours, 30 minutes up to 7
    days, 2 hours up to 30 days.

    A POI where your account has no live data service answers 404. When we
    can't read our monitoring, the call answers 503. Try again shortly.

    Args:
        code (str):  Example: 4IPS.
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataPoiUtilisationResponse200]
     """


    kwargs = _get_kwargs(
        code=code,
from_=from_,
to=to,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    code: str,
    *,
    client: AuthenticatedClient,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,

) -> Error | GetDataPoiUtilisationResponse200 | None:
    """ Get POI Utilisation

     >**Required Scope(s):** data:read

    Returns a POI's utilisation over a window. It is the series the portal's
    Utilisation chart draws, in Mbps. It has the NNI's traffic (every
    supplier link into the POI, summed) and the POI's traffic on its outer
    tag on our BNG. It also has the NNI's planned capacity. Both traffic
    figures cover the whole POI and every customer's traffic. You can use
    them to see whether congestion is ours before you raise a fault.

    The window is the last 24 hours unless you send `from` and `to`. It can
    reach back at most 30 days. Its points are as far apart as the portal's
    chart for that length: 5 minutes up to 24 hours, 30 minutes up to 7
    days, 2 hours up to 30 days.

    A POI where your account has no live data service answers 404. When we
    can't read our monitoring, the call answers 503. Try again shortly.

    Args:
        code (str):  Example: 4IPS.
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataPoiUtilisationResponse200
     """


    return sync_detailed(
        code=code,
client=client,
from_=from_,
to=to,

    ).parsed

async def asyncio_detailed(
    code: str,
    *,
    client: AuthenticatedClient,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,

) -> Response[Error | GetDataPoiUtilisationResponse200]:
    """ Get POI Utilisation

     >**Required Scope(s):** data:read

    Returns a POI's utilisation over a window. It is the series the portal's
    Utilisation chart draws, in Mbps. It has the NNI's traffic (every
    supplier link into the POI, summed) and the POI's traffic on its outer
    tag on our BNG. It also has the NNI's planned capacity. Both traffic
    figures cover the whole POI and every customer's traffic. You can use
    them to see whether congestion is ours before you raise a fault.

    The window is the last 24 hours unless you send `from` and `to`. It can
    reach back at most 30 days. Its points are as far apart as the portal's
    chart for that length: 5 minutes up to 24 hours, 30 minutes up to 7
    days, 2 hours up to 30 days.

    A POI where your account has no live data service answers 404. When we
    can't read our monitoring, the call answers 503. Try again shortly.

    Args:
        code (str):  Example: 4IPS.
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataPoiUtilisationResponse200]
     """


    kwargs = _get_kwargs(
        code=code,
from_=from_,
to=to,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    code: str,
    *,
    client: AuthenticatedClient,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,

) -> Error | GetDataPoiUtilisationResponse200 | None:
    """ Get POI Utilisation

     >**Required Scope(s):** data:read

    Returns a POI's utilisation over a window. It is the series the portal's
    Utilisation chart draws, in Mbps. It has the NNI's traffic (every
    supplier link into the POI, summed) and the POI's traffic on its outer
    tag on our BNG. It also has the NNI's planned capacity. Both traffic
    figures cover the whole POI and every customer's traffic. You can use
    them to see whether congestion is ours before you raise a fault.

    The window is the last 24 hours unless you send `from` and `to`. It can
    reach back at most 30 days. Its points are as far apart as the portal's
    chart for that length: 5 minutes up to 24 hours, 30 minutes up to 7
    days, 2 hours up to 30 days.

    A POI where your account has no live data service answers 404. When we
    can't read our monitoring, the call answers 503. Try again shortly.

    Args:
        code (str):  Example: 4IPS.
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataPoiUtilisationResponse200
     """


    return (await asyncio_detailed(
        code=code,
client=client,
from_=from_,
to=to,

    )).parsed
