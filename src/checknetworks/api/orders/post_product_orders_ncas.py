from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_product_orders_ncas_body import PostProductOrdersNcasBody
from ...models.post_product_orders_ncas_response_200 import PostProductOrdersNcasResponse200
from typing import cast



def _get_kwargs(
    *,
    body: PostProductOrdersNcasBody,
    idempotency_key: str,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/nbn/orders/products/ncas",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | PostProductOrdersNcasResponse200 | None:
    if response.status_code == 200:
        response_200 = PostProductOrdersNcasResponse200.from_dict(response.json())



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

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | PostProductOrdersNcasResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PostProductOrdersNcasBody,
    idempotency_key: str,

) -> Response[Error | PostProductOrdersNcasResponse200]:
    """ Submit an Order to NBN for a NCAS Product

     NCAS Products include: FTTB, FTTC and FTTN

    Limit: 30 per minute for the account (carrier write).


    A successful submission will result in an "Acknowledged" response.
    The order status can be checked when viewing the Order Details.

    If nbn cannot accept an order as Check Networks sent it, the answer is
    still a success, with `state` "PendingReview" and the order's PND as its
    `id`: the fault is ours, and Check Networks will correct and resubmit it.
    Poll the PND on the Order Details. A genuine refusal from nbn, such as
    informed consent not evidenced or no NTD capacity, is a 422 instead.

    Use the Callbacks API to register a callback URL for receiving
    notifications when the order is "Accepted", "Complete" or "Rejected".

    Use the Service Qualification API first — it lists the copper pairs at the
    premises with the Service Class of each, which determines what this order
    needs.


    VALIDATION>

    An order runs over a copper pair rather than an NTD, so `copperPairId`
    names the pair it uses: an existing CPI, or "NEW" for a new line. An order
    is then one of three things: a connection on that pair, a Service Transfer
    (adding `transferType`, `serviceRef` and `customerAuthorityDate`), or a
    Connect Outstanding (as a transfer, but without `serviceRef` — the
    previous occupant's AVC is unknown).

    Orders are checked against the Service Qualification for the Location
    before they are sent to nbn, so a mistake comes straight back as a 422
    with the reason — no order is created at nbn when an error is found in
    pre-validation. The reasons are:

     - `location_not_serviceable` the Location cannot take a service
     - `wrong_access_technology` the Location is not FTTB, FTTC or FTTN — use the order endpoint for its
    access technology
     - `copper_pair_id_required` supply a copper pair (CPI #) or "NEW"
     - `unknown_copper_pair` no such copper pair at this Location
     - `copper_pair_not_available` that pair carries a service — transfer it, or choose another pair
     - `new_pair_not_allowed` the premises has a spare pair, so a new line cannot be ordered
     - `appointment_required` this order needs an appointment — see the `appointmentId` field for the
    Demand Type it takes
     - `appointment_not_allowed` no appointment is required for this order
     - `appointment_wrong_demand_type` the appointment is not the Demand Type this order needs
     - `transfer_type_invalid` / `transfer_type_unsupported` see the `transferType` field for the
    accepted values
     - `service_ref_required` / `service_ref_not_allowed` only a Service Transfer names the AVC being
    taken over
     - `avc_mismatch` nbn does not report that AVC on that copper pair — check both
     - `authority_date_required` / `authority_date_invalid` / `authority_date_in_future` /
    `authority_date_expired` the Customer Authority must be dated within the last 45 calendar days
     - `pots_interconnect_required` a Service Class 12 Active line must name the phone service being
    transitioned
     - `pots_interconnect_not_allowed` the line does not transition a phone service
     - `central_splitter_not_allowed` a central splitter can only be installed on a Service Class 12
    line
     - `installation_workforce_not_allowed` no installation is being performed
     - `installation_workforce_invalid` see the `installationWorkforce` field for the accepted values
     - `bandwidth_sku_required` / `bandwidth_sku_not_eligible` / `sla_sku_not_eligible` use the Product
    Qualification APIs for the selectable options
     - `order_reference_required` / `order_reference_invalid` up to 35 characters of letters, numbers,
    underscores, hyphens and periods
     - `informed_consent_required` confirm the End User has given Informed Consent
     - `vlan_mode_invalid` / `uni_vlan_id_required` / `uni_vlan_id_invalid` / `uni_vlan_id_not_allowed`
    `uniVlanId` applies only when `vlanMode` is "Tagged"

    Args:
        idempotency_key (str):
        body (PostProductOrdersNcasBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostProductOrdersNcasResponse200]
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
    body: PostProductOrdersNcasBody,
    idempotency_key: str,

) -> Error | PostProductOrdersNcasResponse200 | None:
    """ Submit an Order to NBN for a NCAS Product

     NCAS Products include: FTTB, FTTC and FTTN

    Limit: 30 per minute for the account (carrier write).


    A successful submission will result in an "Acknowledged" response.
    The order status can be checked when viewing the Order Details.

    If nbn cannot accept an order as Check Networks sent it, the answer is
    still a success, with `state` "PendingReview" and the order's PND as its
    `id`: the fault is ours, and Check Networks will correct and resubmit it.
    Poll the PND on the Order Details. A genuine refusal from nbn, such as
    informed consent not evidenced or no NTD capacity, is a 422 instead.

    Use the Callbacks API to register a callback URL for receiving
    notifications when the order is "Accepted", "Complete" or "Rejected".

    Use the Service Qualification API first — it lists the copper pairs at the
    premises with the Service Class of each, which determines what this order
    needs.


    VALIDATION>

    An order runs over a copper pair rather than an NTD, so `copperPairId`
    names the pair it uses: an existing CPI, or "NEW" for a new line. An order
    is then one of three things: a connection on that pair, a Service Transfer
    (adding `transferType`, `serviceRef` and `customerAuthorityDate`), or a
    Connect Outstanding (as a transfer, but without `serviceRef` — the
    previous occupant's AVC is unknown).

    Orders are checked against the Service Qualification for the Location
    before they are sent to nbn, so a mistake comes straight back as a 422
    with the reason — no order is created at nbn when an error is found in
    pre-validation. The reasons are:

     - `location_not_serviceable` the Location cannot take a service
     - `wrong_access_technology` the Location is not FTTB, FTTC or FTTN — use the order endpoint for its
    access technology
     - `copper_pair_id_required` supply a copper pair (CPI #) or "NEW"
     - `unknown_copper_pair` no such copper pair at this Location
     - `copper_pair_not_available` that pair carries a service — transfer it, or choose another pair
     - `new_pair_not_allowed` the premises has a spare pair, so a new line cannot be ordered
     - `appointment_required` this order needs an appointment — see the `appointmentId` field for the
    Demand Type it takes
     - `appointment_not_allowed` no appointment is required for this order
     - `appointment_wrong_demand_type` the appointment is not the Demand Type this order needs
     - `transfer_type_invalid` / `transfer_type_unsupported` see the `transferType` field for the
    accepted values
     - `service_ref_required` / `service_ref_not_allowed` only a Service Transfer names the AVC being
    taken over
     - `avc_mismatch` nbn does not report that AVC on that copper pair — check both
     - `authority_date_required` / `authority_date_invalid` / `authority_date_in_future` /
    `authority_date_expired` the Customer Authority must be dated within the last 45 calendar days
     - `pots_interconnect_required` a Service Class 12 Active line must name the phone service being
    transitioned
     - `pots_interconnect_not_allowed` the line does not transition a phone service
     - `central_splitter_not_allowed` a central splitter can only be installed on a Service Class 12
    line
     - `installation_workforce_not_allowed` no installation is being performed
     - `installation_workforce_invalid` see the `installationWorkforce` field for the accepted values
     - `bandwidth_sku_required` / `bandwidth_sku_not_eligible` / `sla_sku_not_eligible` use the Product
    Qualification APIs for the selectable options
     - `order_reference_required` / `order_reference_invalid` up to 35 characters of letters, numbers,
    underscores, hyphens and periods
     - `informed_consent_required` confirm the End User has given Informed Consent
     - `vlan_mode_invalid` / `uni_vlan_id_required` / `uni_vlan_id_invalid` / `uni_vlan_id_not_allowed`
    `uniVlanId` applies only when `vlanMode` is "Tagged"

    Args:
        idempotency_key (str):
        body (PostProductOrdersNcasBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostProductOrdersNcasResponse200
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PostProductOrdersNcasBody,
    idempotency_key: str,

) -> Response[Error | PostProductOrdersNcasResponse200]:
    """ Submit an Order to NBN for a NCAS Product

     NCAS Products include: FTTB, FTTC and FTTN

    Limit: 30 per minute for the account (carrier write).


    A successful submission will result in an "Acknowledged" response.
    The order status can be checked when viewing the Order Details.

    If nbn cannot accept an order as Check Networks sent it, the answer is
    still a success, with `state` "PendingReview" and the order's PND as its
    `id`: the fault is ours, and Check Networks will correct and resubmit it.
    Poll the PND on the Order Details. A genuine refusal from nbn, such as
    informed consent not evidenced or no NTD capacity, is a 422 instead.

    Use the Callbacks API to register a callback URL for receiving
    notifications when the order is "Accepted", "Complete" or "Rejected".

    Use the Service Qualification API first — it lists the copper pairs at the
    premises with the Service Class of each, which determines what this order
    needs.


    VALIDATION>

    An order runs over a copper pair rather than an NTD, so `copperPairId`
    names the pair it uses: an existing CPI, or "NEW" for a new line. An order
    is then one of three things: a connection on that pair, a Service Transfer
    (adding `transferType`, `serviceRef` and `customerAuthorityDate`), or a
    Connect Outstanding (as a transfer, but without `serviceRef` — the
    previous occupant's AVC is unknown).

    Orders are checked against the Service Qualification for the Location
    before they are sent to nbn, so a mistake comes straight back as a 422
    with the reason — no order is created at nbn when an error is found in
    pre-validation. The reasons are:

     - `location_not_serviceable` the Location cannot take a service
     - `wrong_access_technology` the Location is not FTTB, FTTC or FTTN — use the order endpoint for its
    access technology
     - `copper_pair_id_required` supply a copper pair (CPI #) or "NEW"
     - `unknown_copper_pair` no such copper pair at this Location
     - `copper_pair_not_available` that pair carries a service — transfer it, or choose another pair
     - `new_pair_not_allowed` the premises has a spare pair, so a new line cannot be ordered
     - `appointment_required` this order needs an appointment — see the `appointmentId` field for the
    Demand Type it takes
     - `appointment_not_allowed` no appointment is required for this order
     - `appointment_wrong_demand_type` the appointment is not the Demand Type this order needs
     - `transfer_type_invalid` / `transfer_type_unsupported` see the `transferType` field for the
    accepted values
     - `service_ref_required` / `service_ref_not_allowed` only a Service Transfer names the AVC being
    taken over
     - `avc_mismatch` nbn does not report that AVC on that copper pair — check both
     - `authority_date_required` / `authority_date_invalid` / `authority_date_in_future` /
    `authority_date_expired` the Customer Authority must be dated within the last 45 calendar days
     - `pots_interconnect_required` a Service Class 12 Active line must name the phone service being
    transitioned
     - `pots_interconnect_not_allowed` the line does not transition a phone service
     - `central_splitter_not_allowed` a central splitter can only be installed on a Service Class 12
    line
     - `installation_workforce_not_allowed` no installation is being performed
     - `installation_workforce_invalid` see the `installationWorkforce` field for the accepted values
     - `bandwidth_sku_required` / `bandwidth_sku_not_eligible` / `sla_sku_not_eligible` use the Product
    Qualification APIs for the selectable options
     - `order_reference_required` / `order_reference_invalid` up to 35 characters of letters, numbers,
    underscores, hyphens and periods
     - `informed_consent_required` confirm the End User has given Informed Consent
     - `vlan_mode_invalid` / `uni_vlan_id_required` / `uni_vlan_id_invalid` / `uni_vlan_id_not_allowed`
    `uniVlanId` applies only when `vlanMode` is "Tagged"

    Args:
        idempotency_key (str):
        body (PostProductOrdersNcasBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostProductOrdersNcasResponse200]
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
    body: PostProductOrdersNcasBody,
    idempotency_key: str,

) -> Error | PostProductOrdersNcasResponse200 | None:
    """ Submit an Order to NBN for a NCAS Product

     NCAS Products include: FTTB, FTTC and FTTN

    Limit: 30 per minute for the account (carrier write).


    A successful submission will result in an "Acknowledged" response.
    The order status can be checked when viewing the Order Details.

    If nbn cannot accept an order as Check Networks sent it, the answer is
    still a success, with `state` "PendingReview" and the order's PND as its
    `id`: the fault is ours, and Check Networks will correct and resubmit it.
    Poll the PND on the Order Details. A genuine refusal from nbn, such as
    informed consent not evidenced or no NTD capacity, is a 422 instead.

    Use the Callbacks API to register a callback URL for receiving
    notifications when the order is "Accepted", "Complete" or "Rejected".

    Use the Service Qualification API first — it lists the copper pairs at the
    premises with the Service Class of each, which determines what this order
    needs.


    VALIDATION>

    An order runs over a copper pair rather than an NTD, so `copperPairId`
    names the pair it uses: an existing CPI, or "NEW" for a new line. An order
    is then one of three things: a connection on that pair, a Service Transfer
    (adding `transferType`, `serviceRef` and `customerAuthorityDate`), or a
    Connect Outstanding (as a transfer, but without `serviceRef` — the
    previous occupant's AVC is unknown).

    Orders are checked against the Service Qualification for the Location
    before they are sent to nbn, so a mistake comes straight back as a 422
    with the reason — no order is created at nbn when an error is found in
    pre-validation. The reasons are:

     - `location_not_serviceable` the Location cannot take a service
     - `wrong_access_technology` the Location is not FTTB, FTTC or FTTN — use the order endpoint for its
    access technology
     - `copper_pair_id_required` supply a copper pair (CPI #) or "NEW"
     - `unknown_copper_pair` no such copper pair at this Location
     - `copper_pair_not_available` that pair carries a service — transfer it, or choose another pair
     - `new_pair_not_allowed` the premises has a spare pair, so a new line cannot be ordered
     - `appointment_required` this order needs an appointment — see the `appointmentId` field for the
    Demand Type it takes
     - `appointment_not_allowed` no appointment is required for this order
     - `appointment_wrong_demand_type` the appointment is not the Demand Type this order needs
     - `transfer_type_invalid` / `transfer_type_unsupported` see the `transferType` field for the
    accepted values
     - `service_ref_required` / `service_ref_not_allowed` only a Service Transfer names the AVC being
    taken over
     - `avc_mismatch` nbn does not report that AVC on that copper pair — check both
     - `authority_date_required` / `authority_date_invalid` / `authority_date_in_future` /
    `authority_date_expired` the Customer Authority must be dated within the last 45 calendar days
     - `pots_interconnect_required` a Service Class 12 Active line must name the phone service being
    transitioned
     - `pots_interconnect_not_allowed` the line does not transition a phone service
     - `central_splitter_not_allowed` a central splitter can only be installed on a Service Class 12
    line
     - `installation_workforce_not_allowed` no installation is being performed
     - `installation_workforce_invalid` see the `installationWorkforce` field for the accepted values
     - `bandwidth_sku_required` / `bandwidth_sku_not_eligible` / `sla_sku_not_eligible` use the Product
    Qualification APIs for the selectable options
     - `order_reference_required` / `order_reference_invalid` up to 35 characters of letters, numbers,
    underscores, hyphens and periods
     - `informed_consent_required` confirm the End User has given Informed Consent
     - `vlan_mode_invalid` / `uni_vlan_id_required` / `uni_vlan_id_invalid` / `uni_vlan_id_not_allowed`
    `uniVlanId` applies only when `vlanMode` is "Tagged"

    Args:
        idempotency_key (str):
        body (PostProductOrdersNcasBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostProductOrdersNcasResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
