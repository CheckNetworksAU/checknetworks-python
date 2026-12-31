from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_usage_summary_response_200 import GetUsageSummaryResponse200
from ...models.get_usage_summary_service_type_item import check_get_usage_summary_service_type_item
from ...models.get_usage_summary_service_type_item import GetUsageSummaryServiceTypeItem
from ...types import UNSET, Unset
from typing import cast
import datetime



def _get_kwargs(
    *,
    from_: datetime.date,
    to: datetime.date,
    service_type: list[GetUsageSummaryServiceTypeItem] | Unset = UNSET,
    service_ref: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    end_user: str | Unset = UNSET,
    changed_since: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to = to.isoformat()
    params["to"] = json_to

    json_service_type: list[str] | Unset = UNSET
    if not isinstance(service_type, Unset):
        json_service_type = []
        for service_type_item_data in service_type:
            service_type_item: str = service_type_item_data
            json_service_type.append(service_type_item)


    params["serviceType"] = json_service_type

    params["serviceRef"] = service_ref

    params["externalRef"] = external_ref

    params["endUser"] = end_user

    params["changedSince"] = changed_since

    params["page"] = page

    params["perPage"] = per_page

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/usage/summary",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetUsageSummaryResponse200 | None:
    if response.status_code == 200:
        response_200 = GetUsageSummaryResponse200.from_dict(response.json())



        return response_200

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetUsageSummaryResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    from_: datetime.date,
    to: datetime.date,
    service_type: list[GetUsageSummaryServiceTypeItem] | Unset = UNSET,
    service_ref: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    end_user: str | Unset = UNSET,
    changed_since: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Response[Error | GetUsageSummaryResponse200]:
    """ Get Usage and Charges per Service

     >**Required Scope(s):** billing:read

    Returns each service's usage for a period, and our charge to you for it
    without GST, one row per service, paged. Use it to bill your own
    customers for usage: calls on a trunk or Residential Line, SMS on a
    number, fax pages on a fax plan, and data on a data service. Every
    trunk, Residential Line, fax plan and data service that was live in the
    period has a row, with zeros when it had no usage. A number has a row
    when it sent or received SMS.

    `from` and `to` are days on your billing calendar with us, the time zone
    your invoices are cut in (`timeZone`). A month's summary covers exactly
    what that month's invoice charges. The period is at most 93 days.

    The charges come from the records our invoices charge. Once a month is
    invoiced, its rows' `invoicedChargeExGst` add up to the usage lines on
    that month's invoice. SMS is the exception to the cent: it is billed as
    one line for the whole account, so each number's charge is rounded on
    its own.

    **When a figure changes.** A call can be re-rated after you read its
    month, before or after it is invoiced. The same request then returns a
    different `totalChargeExGst` and a later `lastChangedAt`, and a re-rate
    after invoicing shows in `correctionChargeExGst`. Store the total you
    billed for each service and period. Ask again with `changedSince` set to
    when you last read, and bill or credit the difference on each row that
    comes back. `provisional` is `true` while a figure can still change
    before it is invoiced.

    A key limited to one end user cannot call this.

    Args:
        from_ (datetime.date):
        to (datetime.date):
        service_type (list[GetUsageSummaryServiceTypeItem] | Unset):
        service_ref (str | Unset):
        external_ref (str | Unset):
        end_user (str | Unset):  Example: 100042.
        changed_since (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetUsageSummaryResponse200]
     """


    kwargs = _get_kwargs(
        from_=from_,
to=to,
service_type=service_type,
service_ref=service_ref,
external_ref=external_ref,
end_user=end_user,
changed_since=changed_since,
page=page,
per_page=per_page,
brand=brand,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    from_: datetime.date,
    to: datetime.date,
    service_type: list[GetUsageSummaryServiceTypeItem] | Unset = UNSET,
    service_ref: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    end_user: str | Unset = UNSET,
    changed_since: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Error | GetUsageSummaryResponse200 | None:
    """ Get Usage and Charges per Service

     >**Required Scope(s):** billing:read

    Returns each service's usage for a period, and our charge to you for it
    without GST, one row per service, paged. Use it to bill your own
    customers for usage: calls on a trunk or Residential Line, SMS on a
    number, fax pages on a fax plan, and data on a data service. Every
    trunk, Residential Line, fax plan and data service that was live in the
    period has a row, with zeros when it had no usage. A number has a row
    when it sent or received SMS.

    `from` and `to` are days on your billing calendar with us, the time zone
    your invoices are cut in (`timeZone`). A month's summary covers exactly
    what that month's invoice charges. The period is at most 93 days.

    The charges come from the records our invoices charge. Once a month is
    invoiced, its rows' `invoicedChargeExGst` add up to the usage lines on
    that month's invoice. SMS is the exception to the cent: it is billed as
    one line for the whole account, so each number's charge is rounded on
    its own.

    **When a figure changes.** A call can be re-rated after you read its
    month, before or after it is invoiced. The same request then returns a
    different `totalChargeExGst` and a later `lastChangedAt`, and a re-rate
    after invoicing shows in `correctionChargeExGst`. Store the total you
    billed for each service and period. Ask again with `changedSince` set to
    when you last read, and bill or credit the difference on each row that
    comes back. `provisional` is `true` while a figure can still change
    before it is invoiced.

    A key limited to one end user cannot call this.

    Args:
        from_ (datetime.date):
        to (datetime.date):
        service_type (list[GetUsageSummaryServiceTypeItem] | Unset):
        service_ref (str | Unset):
        external_ref (str | Unset):
        end_user (str | Unset):  Example: 100042.
        changed_since (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetUsageSummaryResponse200
     """


    return sync_detailed(
        client=client,
from_=from_,
to=to,
service_type=service_type,
service_ref=service_ref,
external_ref=external_ref,
end_user=end_user,
changed_since=changed_since,
page=page,
per_page=per_page,
brand=brand,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    from_: datetime.date,
    to: datetime.date,
    service_type: list[GetUsageSummaryServiceTypeItem] | Unset = UNSET,
    service_ref: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    end_user: str | Unset = UNSET,
    changed_since: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Response[Error | GetUsageSummaryResponse200]:
    """ Get Usage and Charges per Service

     >**Required Scope(s):** billing:read

    Returns each service's usage for a period, and our charge to you for it
    without GST, one row per service, paged. Use it to bill your own
    customers for usage: calls on a trunk or Residential Line, SMS on a
    number, fax pages on a fax plan, and data on a data service. Every
    trunk, Residential Line, fax plan and data service that was live in the
    period has a row, with zeros when it had no usage. A number has a row
    when it sent or received SMS.

    `from` and `to` are days on your billing calendar with us, the time zone
    your invoices are cut in (`timeZone`). A month's summary covers exactly
    what that month's invoice charges. The period is at most 93 days.

    The charges come from the records our invoices charge. Once a month is
    invoiced, its rows' `invoicedChargeExGst` add up to the usage lines on
    that month's invoice. SMS is the exception to the cent: it is billed as
    one line for the whole account, so each number's charge is rounded on
    its own.

    **When a figure changes.** A call can be re-rated after you read its
    month, before or after it is invoiced. The same request then returns a
    different `totalChargeExGst` and a later `lastChangedAt`, and a re-rate
    after invoicing shows in `correctionChargeExGst`. Store the total you
    billed for each service and period. Ask again with `changedSince` set to
    when you last read, and bill or credit the difference on each row that
    comes back. `provisional` is `true` while a figure can still change
    before it is invoiced.

    A key limited to one end user cannot call this.

    Args:
        from_ (datetime.date):
        to (datetime.date):
        service_type (list[GetUsageSummaryServiceTypeItem] | Unset):
        service_ref (str | Unset):
        external_ref (str | Unset):
        end_user (str | Unset):  Example: 100042.
        changed_since (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetUsageSummaryResponse200]
     """


    kwargs = _get_kwargs(
        from_=from_,
to=to,
service_type=service_type,
service_ref=service_ref,
external_ref=external_ref,
end_user=end_user,
changed_since=changed_since,
page=page,
per_page=per_page,
brand=brand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    from_: datetime.date,
    to: datetime.date,
    service_type: list[GetUsageSummaryServiceTypeItem] | Unset = UNSET,
    service_ref: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    end_user: str | Unset = UNSET,
    changed_since: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Error | GetUsageSummaryResponse200 | None:
    """ Get Usage and Charges per Service

     >**Required Scope(s):** billing:read

    Returns each service's usage for a period, and our charge to you for it
    without GST, one row per service, paged. Use it to bill your own
    customers for usage: calls on a trunk or Residential Line, SMS on a
    number, fax pages on a fax plan, and data on a data service. Every
    trunk, Residential Line, fax plan and data service that was live in the
    period has a row, with zeros when it had no usage. A number has a row
    when it sent or received SMS.

    `from` and `to` are days on your billing calendar with us, the time zone
    your invoices are cut in (`timeZone`). A month's summary covers exactly
    what that month's invoice charges. The period is at most 93 days.

    The charges come from the records our invoices charge. Once a month is
    invoiced, its rows' `invoicedChargeExGst` add up to the usage lines on
    that month's invoice. SMS is the exception to the cent: it is billed as
    one line for the whole account, so each number's charge is rounded on
    its own.

    **When a figure changes.** A call can be re-rated after you read its
    month, before or after it is invoiced. The same request then returns a
    different `totalChargeExGst` and a later `lastChangedAt`, and a re-rate
    after invoicing shows in `correctionChargeExGst`. Store the total you
    billed for each service and period. Ask again with `changedSince` set to
    when you last read, and bill or credit the difference on each row that
    comes back. `provisional` is `true` while a figure can still change
    before it is invoiced.

    A key limited to one end user cannot call this.

    Args:
        from_ (datetime.date):
        to (datetime.date):
        service_type (list[GetUsageSummaryServiceTypeItem] | Unset):
        service_ref (str | Unset):
        external_ref (str | Unset):
        end_user (str | Unset):  Example: 100042.
        changed_since (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetUsageSummaryResponse200
     """


    return (await asyncio_detailed(
        client=client,
from_=from_,
to=to,
service_type=service_type,
service_ref=service_ref,
external_ref=external_ref,
end_user=end_user,
changed_since=changed_since,
page=page,
per_page=per_page,
brand=brand,

    )).parsed
