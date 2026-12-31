from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.import_retail_plan_destinations_body import ImportRetailPlanDestinationsBody
from ...models.import_retail_plan_destinations_response_200 import ImportRetailPlanDestinationsResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    plan_id: UUID,
    *,
    body: ImportRetailPlanDestinationsBody,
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
        "method": "post",
        "url": "/retail/plans/{plan_id}/destinations/import".format(plan_id=quote(str(plan_id), safe=""),),
        "params": params,
    }

    _kwargs["files"] = body.to_multipart()


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ImportRetailPlanDestinationsResponse200 | None:
    if response.status_code == 200:
        response_200 = ImportRetailPlanDestinationsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ImportRetailPlanDestinationsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    plan_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ImportRetailPlanDestinationsBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | ImportRetailPlanDestinationsResponse200]:
    """ Import Plan Destinations

     >**Required Scope(s):** retail:update

    Loads a CSV into the plan's draft, opening the draft first when there is
    none. The file has the portal's columns, with a header row, in any order:

    ```
    name,prefix,per_minute_rate,connection_fee_rate,minimum_charge_rate,first_increment_seconds,subseque
    nt_increment_seconds
    Australia Mobile,614,0.03,0.05,0,60,60
    ```

    `name`, `prefix` and `per_minute_rate` are required on each row. The fee
    and minimum default to `0`, and the increments to `60`. Rates are dollars,
    **ex-GST**, to at most 5 decimal places. The file can have at most 20,000
    rows.

    The import is all or nothing. A file with any bad row is refused with
    `422`, which names the first ten bad lines. The draft is left as it was.

    `mode` is `replace` or `merge`. With `replace`, the draft becomes exactly
    the file. With `merge`, the file's rows are added, or replace those with
    the same prefix, and the rest stay.

    Args:
        plan_id (UUID):
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (ImportRetailPlanDestinationsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ImportRetailPlanDestinationsResponse200]
     """


    kwargs = _get_kwargs(
        plan_id=plan_id,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    plan_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ImportRetailPlanDestinationsBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | ImportRetailPlanDestinationsResponse200 | None:
    """ Import Plan Destinations

     >**Required Scope(s):** retail:update

    Loads a CSV into the plan's draft, opening the draft first when there is
    none. The file has the portal's columns, with a header row, in any order:

    ```
    name,prefix,per_minute_rate,connection_fee_rate,minimum_charge_rate,first_increment_seconds,subseque
    nt_increment_seconds
    Australia Mobile,614,0.03,0.05,0,60,60
    ```

    `name`, `prefix` and `per_minute_rate` are required on each row. The fee
    and minimum default to `0`, and the increments to `60`. Rates are dollars,
    **ex-GST**, to at most 5 decimal places. The file can have at most 20,000
    rows.

    The import is all or nothing. A file with any bad row is refused with
    `422`, which names the first ten bad lines. The draft is left as it was.

    `mode` is `replace` or `merge`. With `replace`, the draft becomes exactly
    the file. With `merge`, the file's rows are added, or replace those with
    the same prefix, and the rest stay.

    Args:
        plan_id (UUID):
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (ImportRetailPlanDestinationsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ImportRetailPlanDestinationsResponse200
     """


    return sync_detailed(
        plan_id=plan_id,
client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    plan_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ImportRetailPlanDestinationsBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | ImportRetailPlanDestinationsResponse200]:
    """ Import Plan Destinations

     >**Required Scope(s):** retail:update

    Loads a CSV into the plan's draft, opening the draft first when there is
    none. The file has the portal's columns, with a header row, in any order:

    ```
    name,prefix,per_minute_rate,connection_fee_rate,minimum_charge_rate,first_increment_seconds,subseque
    nt_increment_seconds
    Australia Mobile,614,0.03,0.05,0,60,60
    ```

    `name`, `prefix` and `per_minute_rate` are required on each row. The fee
    and minimum default to `0`, and the increments to `60`. Rates are dollars,
    **ex-GST**, to at most 5 decimal places. The file can have at most 20,000
    rows.

    The import is all or nothing. A file with any bad row is refused with
    `422`, which names the first ten bad lines. The draft is left as it was.

    `mode` is `replace` or `merge`. With `replace`, the draft becomes exactly
    the file. With `merge`, the file's rows are added, or replace those with
    the same prefix, and the rest stay.

    Args:
        plan_id (UUID):
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (ImportRetailPlanDestinationsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ImportRetailPlanDestinationsResponse200]
     """


    kwargs = _get_kwargs(
        plan_id=plan_id,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    plan_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ImportRetailPlanDestinationsBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | ImportRetailPlanDestinationsResponse200 | None:
    """ Import Plan Destinations

     >**Required Scope(s):** retail:update

    Loads a CSV into the plan's draft, opening the draft first when there is
    none. The file has the portal's columns, with a header row, in any order:

    ```
    name,prefix,per_minute_rate,connection_fee_rate,minimum_charge_rate,first_increment_seconds,subseque
    nt_increment_seconds
    Australia Mobile,614,0.03,0.05,0,60,60
    ```

    `name`, `prefix` and `per_minute_rate` are required on each row. The fee
    and minimum default to `0`, and the increments to `60`. Rates are dollars,
    **ex-GST**, to at most 5 decimal places. The file can have at most 20,000
    rows.

    The import is all or nothing. A file with any bad row is refused with
    `422`, which names the first ten bad lines. The draft is left as it was.

    `mode` is `replace` or `merge`. With `replace`, the draft becomes exactly
    the file. With `merge`, the file's rows are added, or replace those with
    the same prefix, and the rest stay.

    Args:
        plan_id (UUID):
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (ImportRetailPlanDestinationsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ImportRetailPlanDestinationsResponse200
     """


    return (await asyncio_detailed(
        plan_id=plan_id,
client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
