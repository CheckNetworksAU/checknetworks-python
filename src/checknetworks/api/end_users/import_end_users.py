from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.import_end_users_files_body import ImportEndUsersFilesBody
from ...models.import_end_users_json_body import ImportEndUsersJsonBody
from ...models.import_end_users_response_200 import ImportEndUsersResponse200
from ...models.import_end_users_response_201 import ImportEndUsersResponse201
from ...models.import_end_users_response_202 import ImportEndUsersResponse202
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    body:    ImportEndUsersFilesBody  |     ImportEndUsersJsonBody  | Unset = UNSET,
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
        "url": "/end-users/imports",
        "params": params,
    }

    if isinstance(body, ImportEndUsersFilesBody):
        _kwargs["files"] = body.to_multipart()

    if isinstance(body, ImportEndUsersJsonBody):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ImportEndUsersResponse200 | ImportEndUsersResponse201 | ImportEndUsersResponse202 | None:
    if response.status_code == 200:
        response_200 = ImportEndUsersResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 201:
        response_201 = ImportEndUsersResponse201.from_dict(response.json())



        return response_201

    if response.status_code == 202:
        response_202 = ImportEndUsersResponse202.from_dict(response.json())



        return response_202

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ImportEndUsersResponse200 | ImportEndUsersResponse201 | ImportEndUsersResponse202]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body:    ImportEndUsersFilesBody  |     ImportEndUsersJsonBody  | Unset = UNSET,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | ImportEndUsersResponse200 | ImportEndUsersResponse201 | ImportEndUsersResponse202]:
    """ Import End Users

     >**Required Scope(s):** end-users:create

    Makes many end users at once. It works as the portal's End User import
    does, with the same checks, duplicate rules and welcome email. Send the
    portal's CSV file as `file` (multipart), or the same columns as JSON
    `rows`, up to 2,000 rows.

    The columns are `type`, `salutation`, `first_name` and `last_name`
    (required), `email`, `phone`, `abn`, `business_name`, `trading_name`,
    `entity_type`, `billing_contact_salutation`, `billing_contact_first_name`,
    `billing_contact_last_name`, `billing_email`, `billing_contact_phone`,
    `billing_address_1`, `billing_address_2`, `billing_suburb`,
    `billing_state`, `billing_postcode`, `external_ref` and `invite`. In
    `rows` you can also use the API's camelCase names, such as `firstName`
    and `billingAddress1`.

    - `type` is `residential` (the default) or `business`. `business_name` is
      required for a business.
    - One `name` column is accepted in place of `first_name` and `last_name`.
      We split it at its last space.
    - The billing contact is who the invoices go to, when not the person in
      the row. A row with any of its columns needs `billing_contact_first_name`
      and `billing_contact_last_name`.
    - A row with `billing_address_1` needs `billing_suburb`, `billing_state`
      and `billing_postcode`.
    - `external_ref` is your own reference.
    - `invite` set to `yes` sends a login invite to the end-user portal at
      `email`.

    We skip a row (`skipped`) when an end user with its email is already
    there. When the row has no email, we skip it when an end user has the
    same name and external reference. We also skip a row when an earlier row
    in the file is the same. A row that fails a check is `failed`, with the
    reason. We still make the other rows.

    `validateOnly: true` runs every check and makes nothing. This is the
    portal's Check File. It answers `200` with what an import would do.
    `sendWelcome: false` holds back the welcome email to each new end user.

    We run up to 200 rows at once and answer `201` with each row's outcome.
    We run more rows on the queue and answer `202` with the import
    `processing`. Read it with `GET /end-users/imports/{importId}` until it
    is `finished`, or `failed` if its run stopped part-way.

    An `Idempotency-Key` is required. A retry with the same key answers the
    first import and never imports the rows twice.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (ImportEndUsersFilesBody):
        body (ImportEndUsersJsonBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ImportEndUsersResponse200 | ImportEndUsersResponse201 | ImportEndUsersResponse202]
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
    body:    ImportEndUsersFilesBody  |     ImportEndUsersJsonBody  | Unset = UNSET,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | ImportEndUsersResponse200 | ImportEndUsersResponse201 | ImportEndUsersResponse202 | None:
    """ Import End Users

     >**Required Scope(s):** end-users:create

    Makes many end users at once. It works as the portal's End User import
    does, with the same checks, duplicate rules and welcome email. Send the
    portal's CSV file as `file` (multipart), or the same columns as JSON
    `rows`, up to 2,000 rows.

    The columns are `type`, `salutation`, `first_name` and `last_name`
    (required), `email`, `phone`, `abn`, `business_name`, `trading_name`,
    `entity_type`, `billing_contact_salutation`, `billing_contact_first_name`,
    `billing_contact_last_name`, `billing_email`, `billing_contact_phone`,
    `billing_address_1`, `billing_address_2`, `billing_suburb`,
    `billing_state`, `billing_postcode`, `external_ref` and `invite`. In
    `rows` you can also use the API's camelCase names, such as `firstName`
    and `billingAddress1`.

    - `type` is `residential` (the default) or `business`. `business_name` is
      required for a business.
    - One `name` column is accepted in place of `first_name` and `last_name`.
      We split it at its last space.
    - The billing contact is who the invoices go to, when not the person in
      the row. A row with any of its columns needs `billing_contact_first_name`
      and `billing_contact_last_name`.
    - A row with `billing_address_1` needs `billing_suburb`, `billing_state`
      and `billing_postcode`.
    - `external_ref` is your own reference.
    - `invite` set to `yes` sends a login invite to the end-user portal at
      `email`.

    We skip a row (`skipped`) when an end user with its email is already
    there. When the row has no email, we skip it when an end user has the
    same name and external reference. We also skip a row when an earlier row
    in the file is the same. A row that fails a check is `failed`, with the
    reason. We still make the other rows.

    `validateOnly: true` runs every check and makes nothing. This is the
    portal's Check File. It answers `200` with what an import would do.
    `sendWelcome: false` holds back the welcome email to each new end user.

    We run up to 200 rows at once and answer `201` with each row's outcome.
    We run more rows on the queue and answer `202` with the import
    `processing`. Read it with `GET /end-users/imports/{importId}` until it
    is `finished`, or `failed` if its run stopped part-way.

    An `Idempotency-Key` is required. A retry with the same key answers the
    first import and never imports the rows twice.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (ImportEndUsersFilesBody):
        body (ImportEndUsersJsonBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ImportEndUsersResponse200 | ImportEndUsersResponse201 | ImportEndUsersResponse202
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
    body:    ImportEndUsersFilesBody  |     ImportEndUsersJsonBody  | Unset = UNSET,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | ImportEndUsersResponse200 | ImportEndUsersResponse201 | ImportEndUsersResponse202]:
    """ Import End Users

     >**Required Scope(s):** end-users:create

    Makes many end users at once. It works as the portal's End User import
    does, with the same checks, duplicate rules and welcome email. Send the
    portal's CSV file as `file` (multipart), or the same columns as JSON
    `rows`, up to 2,000 rows.

    The columns are `type`, `salutation`, `first_name` and `last_name`
    (required), `email`, `phone`, `abn`, `business_name`, `trading_name`,
    `entity_type`, `billing_contact_salutation`, `billing_contact_first_name`,
    `billing_contact_last_name`, `billing_email`, `billing_contact_phone`,
    `billing_address_1`, `billing_address_2`, `billing_suburb`,
    `billing_state`, `billing_postcode`, `external_ref` and `invite`. In
    `rows` you can also use the API's camelCase names, such as `firstName`
    and `billingAddress1`.

    - `type` is `residential` (the default) or `business`. `business_name` is
      required for a business.
    - One `name` column is accepted in place of `first_name` and `last_name`.
      We split it at its last space.
    - The billing contact is who the invoices go to, when not the person in
      the row. A row with any of its columns needs `billing_contact_first_name`
      and `billing_contact_last_name`.
    - A row with `billing_address_1` needs `billing_suburb`, `billing_state`
      and `billing_postcode`.
    - `external_ref` is your own reference.
    - `invite` set to `yes` sends a login invite to the end-user portal at
      `email`.

    We skip a row (`skipped`) when an end user with its email is already
    there. When the row has no email, we skip it when an end user has the
    same name and external reference. We also skip a row when an earlier row
    in the file is the same. A row that fails a check is `failed`, with the
    reason. We still make the other rows.

    `validateOnly: true` runs every check and makes nothing. This is the
    portal's Check File. It answers `200` with what an import would do.
    `sendWelcome: false` holds back the welcome email to each new end user.

    We run up to 200 rows at once and answer `201` with each row's outcome.
    We run more rows on the queue and answer `202` with the import
    `processing`. Read it with `GET /end-users/imports/{importId}` until it
    is `finished`, or `failed` if its run stopped part-way.

    An `Idempotency-Key` is required. A retry with the same key answers the
    first import and never imports the rows twice.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (ImportEndUsersFilesBody):
        body (ImportEndUsersJsonBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ImportEndUsersResponse200 | ImportEndUsersResponse201 | ImportEndUsersResponse202]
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
    body:    ImportEndUsersFilesBody  |     ImportEndUsersJsonBody  | Unset = UNSET,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | ImportEndUsersResponse200 | ImportEndUsersResponse201 | ImportEndUsersResponse202 | None:
    """ Import End Users

     >**Required Scope(s):** end-users:create

    Makes many end users at once. It works as the portal's End User import
    does, with the same checks, duplicate rules and welcome email. Send the
    portal's CSV file as `file` (multipart), or the same columns as JSON
    `rows`, up to 2,000 rows.

    The columns are `type`, `salutation`, `first_name` and `last_name`
    (required), `email`, `phone`, `abn`, `business_name`, `trading_name`,
    `entity_type`, `billing_contact_salutation`, `billing_contact_first_name`,
    `billing_contact_last_name`, `billing_email`, `billing_contact_phone`,
    `billing_address_1`, `billing_address_2`, `billing_suburb`,
    `billing_state`, `billing_postcode`, `external_ref` and `invite`. In
    `rows` you can also use the API's camelCase names, such as `firstName`
    and `billingAddress1`.

    - `type` is `residential` (the default) or `business`. `business_name` is
      required for a business.
    - One `name` column is accepted in place of `first_name` and `last_name`.
      We split it at its last space.
    - The billing contact is who the invoices go to, when not the person in
      the row. A row with any of its columns needs `billing_contact_first_name`
      and `billing_contact_last_name`.
    - A row with `billing_address_1` needs `billing_suburb`, `billing_state`
      and `billing_postcode`.
    - `external_ref` is your own reference.
    - `invite` set to `yes` sends a login invite to the end-user portal at
      `email`.

    We skip a row (`skipped`) when an end user with its email is already
    there. When the row has no email, we skip it when an end user has the
    same name and external reference. We also skip a row when an earlier row
    in the file is the same. A row that fails a check is `failed`, with the
    reason. We still make the other rows.

    `validateOnly: true` runs every check and makes nothing. This is the
    portal's Check File. It answers `200` with what an import would do.
    `sendWelcome: false` holds back the welcome email to each new end user.

    We run up to 200 rows at once and answer `201` with each row's outcome.
    We run more rows on the queue and answer `202` with the import
    `processing`. Read it with `GET /end-users/imports/{importId}` until it
    is `finished`, or `failed` if its run stopped part-way.

    An `Idempotency-Key` is required. A retry with the same key answers the
    first import and never imports the rows twice.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (ImportEndUsersFilesBody):
        body (ImportEndUsersJsonBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ImportEndUsersResponse200 | ImportEndUsersResponse201 | ImportEndUsersResponse202
     """


    return (await asyncio_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
