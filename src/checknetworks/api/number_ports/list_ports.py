from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_ports_direction import check_list_ports_direction
from ...models.list_ports_direction import ListPortsDirection
from ...models.list_ports_format import check_list_ports_format
from ...models.list_ports_format import ListPortsFormat
from ...models.list_ports_group import check_list_ports_group
from ...models.list_ports_group import ListPortsGroup
from ...models.list_ports_needs_attention import check_list_ports_needs_attention
from ...models.list_ports_needs_attention import ListPortsNeedsAttention
from ...models.list_ports_response_200 import ListPortsResponse200
from ...models.port_state import check_port_state
from ...models.port_state import PortState
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    direction: ListPortsDirection | Unset = UNSET,
    group: ListPortsGroup | Unset = UNSET,
    state: PortState | Unset = UNSET,
    number: str | Unset = UNSET,
    needs_attention: ListPortsNeedsAttention | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    port_group: str | Unset = UNSET,
    end_user: str | Unset = UNSET,
    format_: ListPortsFormat | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_direction: str | Unset = UNSET
    if not isinstance(direction, Unset):
        json_direction = direction

    params["direction"] = json_direction

    json_group: str | Unset = UNSET
    if not isinstance(group, Unset):
        json_group = group

    params["group"] = json_group

    json_state: str | Unset = UNSET
    if not isinstance(state, Unset):
        json_state = state

    params["state"] = json_state

    params["number"] = number

    json_needs_attention: str | Unset = UNSET
    if not isinstance(needs_attention, Unset):
        json_needs_attention = needs_attention

    params["needsAttention"] = json_needs_attention

    params["externalRef"] = external_ref

    params["portGroup"] = port_group

    params["endUser"] = end_user

    json_format_: str | Unset = UNSET
    if not isinstance(format_, Unset):
        json_format_ = format_

    params["format"] = json_format_

    params["page"] = page

    params["perPage"] = per_page

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/ports",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListPortsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListPortsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListPortsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    direction: ListPortsDirection | Unset = UNSET,
    group: ListPortsGroup | Unset = UNSET,
    state: PortState | Unset = UNSET,
    number: str | Unset = UNSET,
    needs_attention: ListPortsNeedsAttention | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    port_group: str | Unset = UNSET,
    end_user: str | Unset = UNSET,
    format_: ListPortsFormat | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Response[Error | ListPortsResponse200]:
    """ List Number Ports

     >**Required Scope(s):** voice:read

    Returns every number port on your account, in and out, newest request
    first, as the portal's Number Ports page lists them. A port-out
    (`direction: out`) is a number leaving you for another carrier. It takes
    its customer's calls with it when it goes. Filter on `direction=out` to
    watch them.

    You can filter by these:

    - `direction`.
    - `group`, which is the portal's tabs: `active`, `completed` and
      `rejected`.
    - `state`.
    - `number`, which is any number on the port, including one inside a CAT C
      range.
    - `needsAttention=true`, which is ports stalled past their step's usual
      time, or past a date they carry. That is a cutover that passed or a
      verification code that lapsed.
    - `externalRef`, which is the reference you gave the port.
    - `portGroup`, which is the older mobile ports lodged together as a list.
    - `endUser`, which is the end user the port is for, or the end user of
      its trunk or Residential Line.

    For a download, set `format=csv` or `format=ndjson`. The response streams
    every matching port instead of paged JSON, and `page` and `perPage` are
    ignored. `csv` has the portal's export columns: `reference`, `requested`,
    `direction`, `numbers`, `state`, `losing_provider`, `end_user`,
    `scheduled_for` and `completed`. Dates are on your account's calendar. So
    `group=active&format=csv` is the portal's export of its Active tab.
    `ndjson` is one `results[]` item per line.

    Args:
        direction (ListPortsDirection | Unset):
        group (ListPortsGroup | Unset):
        state (PortState | Unset): A number port's real state: the step it is at, not a summary.
            The same id
            is a port's `state` on `GET /ports` and its `step.id` on the port webhooks.
            Each state waits on one party (`waitingOn`):

            | State | Track | `waitingOn` |
            |---|---|---|
            | `draft` | mobile, asked for in the portal | `wholesaler`: make the new trunk or Teams
            service the port goes to; the port is submitted and its code texted once you do. A port
            you request by API is never a draft |
            | `awaiting_authority` | fixed line, 13/1300/1800, sent to the holder | `wholesaler`: the
            number's holder confirms the Porting Authority by the emailed link; resend it if they need
            a new one. Cancelled after 14 days without |
            | `requested` | every port-in | `us`: we check the request and send it to the losing
            carrier |
            | `submitted` | fixed line, 13/1300/1800 | `losingCarrier`: with the losing carrier for
            approval |
            | `confirmed` | fixed line, 13/1300/1800 | `us`: approved; we book the cutover |
            | `scheduled` | fixed line, 13/1300/1800 | `losingCarrier`: the cutover is booked; the
            number moves on the day |
            | `ppv_sent` | mobile | `wholesaler`: enter the verification code the number's holder was
            sent |
            | `ppv_validated` | mobile | `us`: we lodge it with the carrier |
            | `submitted_upstream` | mobile | `losingCarrier`: lodged; waiting for the number to move
            |
            | `port_out_requested` | port-out | `us`: our team reviews the gaining carrier's request |
            | `port_out_approved` | port-out | `gainingCarrier`: approved; waiting for the gaining
            carrier to take the number |
            | `activated` | port-in, finished | null: the number is live on our network |
            | `ported_away` | port-out, finished | null: the number has left |
            | `rejected` | finished | null: refused; `statusReason` says why |
            | `cancelled` | finished | null: withdrawn or cancelled; `statusReason` says why |

            A `submitted`, `confirmed` or `scheduled` port waits on `us` while its
            `withdrawalRequestedAt` is set: we are cancelling it with the carrier.
             Example: ppv_sent.
        number (str | Unset):
        needs_attention (ListPortsNeedsAttention | Unset):
        external_ref (str | Unset):
        port_group (str | Unset):
        end_user (str | Unset):  Example: 100042.
        format_ (ListPortsFormat | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListPortsResponse200]
     """


    kwargs = _get_kwargs(
        direction=direction,
group=group,
state=state,
number=number,
needs_attention=needs_attention,
external_ref=external_ref,
port_group=port_group,
end_user=end_user,
format_=format_,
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
    direction: ListPortsDirection | Unset = UNSET,
    group: ListPortsGroup | Unset = UNSET,
    state: PortState | Unset = UNSET,
    number: str | Unset = UNSET,
    needs_attention: ListPortsNeedsAttention | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    port_group: str | Unset = UNSET,
    end_user: str | Unset = UNSET,
    format_: ListPortsFormat | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Error | ListPortsResponse200 | None:
    """ List Number Ports

     >**Required Scope(s):** voice:read

    Returns every number port on your account, in and out, newest request
    first, as the portal's Number Ports page lists them. A port-out
    (`direction: out`) is a number leaving you for another carrier. It takes
    its customer's calls with it when it goes. Filter on `direction=out` to
    watch them.

    You can filter by these:

    - `direction`.
    - `group`, which is the portal's tabs: `active`, `completed` and
      `rejected`.
    - `state`.
    - `number`, which is any number on the port, including one inside a CAT C
      range.
    - `needsAttention=true`, which is ports stalled past their step's usual
      time, or past a date they carry. That is a cutover that passed or a
      verification code that lapsed.
    - `externalRef`, which is the reference you gave the port.
    - `portGroup`, which is the older mobile ports lodged together as a list.
    - `endUser`, which is the end user the port is for, or the end user of
      its trunk or Residential Line.

    For a download, set `format=csv` or `format=ndjson`. The response streams
    every matching port instead of paged JSON, and `page` and `perPage` are
    ignored. `csv` has the portal's export columns: `reference`, `requested`,
    `direction`, `numbers`, `state`, `losing_provider`, `end_user`,
    `scheduled_for` and `completed`. Dates are on your account's calendar. So
    `group=active&format=csv` is the portal's export of its Active tab.
    `ndjson` is one `results[]` item per line.

    Args:
        direction (ListPortsDirection | Unset):
        group (ListPortsGroup | Unset):
        state (PortState | Unset): A number port's real state: the step it is at, not a summary.
            The same id
            is a port's `state` on `GET /ports` and its `step.id` on the port webhooks.
            Each state waits on one party (`waitingOn`):

            | State | Track | `waitingOn` |
            |---|---|---|
            | `draft` | mobile, asked for in the portal | `wholesaler`: make the new trunk or Teams
            service the port goes to; the port is submitted and its code texted once you do. A port
            you request by API is never a draft |
            | `awaiting_authority` | fixed line, 13/1300/1800, sent to the holder | `wholesaler`: the
            number's holder confirms the Porting Authority by the emailed link; resend it if they need
            a new one. Cancelled after 14 days without |
            | `requested` | every port-in | `us`: we check the request and send it to the losing
            carrier |
            | `submitted` | fixed line, 13/1300/1800 | `losingCarrier`: with the losing carrier for
            approval |
            | `confirmed` | fixed line, 13/1300/1800 | `us`: approved; we book the cutover |
            | `scheduled` | fixed line, 13/1300/1800 | `losingCarrier`: the cutover is booked; the
            number moves on the day |
            | `ppv_sent` | mobile | `wholesaler`: enter the verification code the number's holder was
            sent |
            | `ppv_validated` | mobile | `us`: we lodge it with the carrier |
            | `submitted_upstream` | mobile | `losingCarrier`: lodged; waiting for the number to move
            |
            | `port_out_requested` | port-out | `us`: our team reviews the gaining carrier's request |
            | `port_out_approved` | port-out | `gainingCarrier`: approved; waiting for the gaining
            carrier to take the number |
            | `activated` | port-in, finished | null: the number is live on our network |
            | `ported_away` | port-out, finished | null: the number has left |
            | `rejected` | finished | null: refused; `statusReason` says why |
            | `cancelled` | finished | null: withdrawn or cancelled; `statusReason` says why |

            A `submitted`, `confirmed` or `scheduled` port waits on `us` while its
            `withdrawalRequestedAt` is set: we are cancelling it with the carrier.
             Example: ppv_sent.
        number (str | Unset):
        needs_attention (ListPortsNeedsAttention | Unset):
        external_ref (str | Unset):
        port_group (str | Unset):
        end_user (str | Unset):  Example: 100042.
        format_ (ListPortsFormat | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListPortsResponse200
     """


    return sync_detailed(
        client=client,
direction=direction,
group=group,
state=state,
number=number,
needs_attention=needs_attention,
external_ref=external_ref,
port_group=port_group,
end_user=end_user,
format_=format_,
page=page,
per_page=per_page,
brand=brand,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    direction: ListPortsDirection | Unset = UNSET,
    group: ListPortsGroup | Unset = UNSET,
    state: PortState | Unset = UNSET,
    number: str | Unset = UNSET,
    needs_attention: ListPortsNeedsAttention | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    port_group: str | Unset = UNSET,
    end_user: str | Unset = UNSET,
    format_: ListPortsFormat | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Response[Error | ListPortsResponse200]:
    """ List Number Ports

     >**Required Scope(s):** voice:read

    Returns every number port on your account, in and out, newest request
    first, as the portal's Number Ports page lists them. A port-out
    (`direction: out`) is a number leaving you for another carrier. It takes
    its customer's calls with it when it goes. Filter on `direction=out` to
    watch them.

    You can filter by these:

    - `direction`.
    - `group`, which is the portal's tabs: `active`, `completed` and
      `rejected`.
    - `state`.
    - `number`, which is any number on the port, including one inside a CAT C
      range.
    - `needsAttention=true`, which is ports stalled past their step's usual
      time, or past a date they carry. That is a cutover that passed or a
      verification code that lapsed.
    - `externalRef`, which is the reference you gave the port.
    - `portGroup`, which is the older mobile ports lodged together as a list.
    - `endUser`, which is the end user the port is for, or the end user of
      its trunk or Residential Line.

    For a download, set `format=csv` or `format=ndjson`. The response streams
    every matching port instead of paged JSON, and `page` and `perPage` are
    ignored. `csv` has the portal's export columns: `reference`, `requested`,
    `direction`, `numbers`, `state`, `losing_provider`, `end_user`,
    `scheduled_for` and `completed`. Dates are on your account's calendar. So
    `group=active&format=csv` is the portal's export of its Active tab.
    `ndjson` is one `results[]` item per line.

    Args:
        direction (ListPortsDirection | Unset):
        group (ListPortsGroup | Unset):
        state (PortState | Unset): A number port's real state: the step it is at, not a summary.
            The same id
            is a port's `state` on `GET /ports` and its `step.id` on the port webhooks.
            Each state waits on one party (`waitingOn`):

            | State | Track | `waitingOn` |
            |---|---|---|
            | `draft` | mobile, asked for in the portal | `wholesaler`: make the new trunk or Teams
            service the port goes to; the port is submitted and its code texted once you do. A port
            you request by API is never a draft |
            | `awaiting_authority` | fixed line, 13/1300/1800, sent to the holder | `wholesaler`: the
            number's holder confirms the Porting Authority by the emailed link; resend it if they need
            a new one. Cancelled after 14 days without |
            | `requested` | every port-in | `us`: we check the request and send it to the losing
            carrier |
            | `submitted` | fixed line, 13/1300/1800 | `losingCarrier`: with the losing carrier for
            approval |
            | `confirmed` | fixed line, 13/1300/1800 | `us`: approved; we book the cutover |
            | `scheduled` | fixed line, 13/1300/1800 | `losingCarrier`: the cutover is booked; the
            number moves on the day |
            | `ppv_sent` | mobile | `wholesaler`: enter the verification code the number's holder was
            sent |
            | `ppv_validated` | mobile | `us`: we lodge it with the carrier |
            | `submitted_upstream` | mobile | `losingCarrier`: lodged; waiting for the number to move
            |
            | `port_out_requested` | port-out | `us`: our team reviews the gaining carrier's request |
            | `port_out_approved` | port-out | `gainingCarrier`: approved; waiting for the gaining
            carrier to take the number |
            | `activated` | port-in, finished | null: the number is live on our network |
            | `ported_away` | port-out, finished | null: the number has left |
            | `rejected` | finished | null: refused; `statusReason` says why |
            | `cancelled` | finished | null: withdrawn or cancelled; `statusReason` says why |

            A `submitted`, `confirmed` or `scheduled` port waits on `us` while its
            `withdrawalRequestedAt` is set: we are cancelling it with the carrier.
             Example: ppv_sent.
        number (str | Unset):
        needs_attention (ListPortsNeedsAttention | Unset):
        external_ref (str | Unset):
        port_group (str | Unset):
        end_user (str | Unset):  Example: 100042.
        format_ (ListPortsFormat | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListPortsResponse200]
     """


    kwargs = _get_kwargs(
        direction=direction,
group=group,
state=state,
number=number,
needs_attention=needs_attention,
external_ref=external_ref,
port_group=port_group,
end_user=end_user,
format_=format_,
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
    direction: ListPortsDirection | Unset = UNSET,
    group: ListPortsGroup | Unset = UNSET,
    state: PortState | Unset = UNSET,
    number: str | Unset = UNSET,
    needs_attention: ListPortsNeedsAttention | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    port_group: str | Unset = UNSET,
    end_user: str | Unset = UNSET,
    format_: ListPortsFormat | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Error | ListPortsResponse200 | None:
    """ List Number Ports

     >**Required Scope(s):** voice:read

    Returns every number port on your account, in and out, newest request
    first, as the portal's Number Ports page lists them. A port-out
    (`direction: out`) is a number leaving you for another carrier. It takes
    its customer's calls with it when it goes. Filter on `direction=out` to
    watch them.

    You can filter by these:

    - `direction`.
    - `group`, which is the portal's tabs: `active`, `completed` and
      `rejected`.
    - `state`.
    - `number`, which is any number on the port, including one inside a CAT C
      range.
    - `needsAttention=true`, which is ports stalled past their step's usual
      time, or past a date they carry. That is a cutover that passed or a
      verification code that lapsed.
    - `externalRef`, which is the reference you gave the port.
    - `portGroup`, which is the older mobile ports lodged together as a list.
    - `endUser`, which is the end user the port is for, or the end user of
      its trunk or Residential Line.

    For a download, set `format=csv` or `format=ndjson`. The response streams
    every matching port instead of paged JSON, and `page` and `perPage` are
    ignored. `csv` has the portal's export columns: `reference`, `requested`,
    `direction`, `numbers`, `state`, `losing_provider`, `end_user`,
    `scheduled_for` and `completed`. Dates are on your account's calendar. So
    `group=active&format=csv` is the portal's export of its Active tab.
    `ndjson` is one `results[]` item per line.

    Args:
        direction (ListPortsDirection | Unset):
        group (ListPortsGroup | Unset):
        state (PortState | Unset): A number port's real state: the step it is at, not a summary.
            The same id
            is a port's `state` on `GET /ports` and its `step.id` on the port webhooks.
            Each state waits on one party (`waitingOn`):

            | State | Track | `waitingOn` |
            |---|---|---|
            | `draft` | mobile, asked for in the portal | `wholesaler`: make the new trunk or Teams
            service the port goes to; the port is submitted and its code texted once you do. A port
            you request by API is never a draft |
            | `awaiting_authority` | fixed line, 13/1300/1800, sent to the holder | `wholesaler`: the
            number's holder confirms the Porting Authority by the emailed link; resend it if they need
            a new one. Cancelled after 14 days without |
            | `requested` | every port-in | `us`: we check the request and send it to the losing
            carrier |
            | `submitted` | fixed line, 13/1300/1800 | `losingCarrier`: with the losing carrier for
            approval |
            | `confirmed` | fixed line, 13/1300/1800 | `us`: approved; we book the cutover |
            | `scheduled` | fixed line, 13/1300/1800 | `losingCarrier`: the cutover is booked; the
            number moves on the day |
            | `ppv_sent` | mobile | `wholesaler`: enter the verification code the number's holder was
            sent |
            | `ppv_validated` | mobile | `us`: we lodge it with the carrier |
            | `submitted_upstream` | mobile | `losingCarrier`: lodged; waiting for the number to move
            |
            | `port_out_requested` | port-out | `us`: our team reviews the gaining carrier's request |
            | `port_out_approved` | port-out | `gainingCarrier`: approved; waiting for the gaining
            carrier to take the number |
            | `activated` | port-in, finished | null: the number is live on our network |
            | `ported_away` | port-out, finished | null: the number has left |
            | `rejected` | finished | null: refused; `statusReason` says why |
            | `cancelled` | finished | null: withdrawn or cancelled; `statusReason` says why |

            A `submitted`, `confirmed` or `scheduled` port waits on `us` while its
            `withdrawalRequestedAt` is set: we are cancelling it with the carrier.
             Example: ppv_sent.
        number (str | Unset):
        needs_attention (ListPortsNeedsAttention | Unset):
        external_ref (str | Unset):
        port_group (str | Unset):
        end_user (str | Unset):  Example: 100042.
        format_ (ListPortsFormat | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListPortsResponse200
     """


    return (await asyncio_detailed(
        client=client,
direction=direction,
group=group,
state=state,
number=number,
needs_attention=needs_attention,
external_ref=external_ref,
port_group=port_group,
end_user=end_user,
format_=format_,
page=page,
per_page=per_page,
brand=brand,

    )).parsed
