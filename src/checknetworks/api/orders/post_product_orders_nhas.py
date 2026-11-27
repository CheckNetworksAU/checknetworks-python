from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_product_orders_nhas_body import PostProductOrdersNhasBody
from ...models.post_product_orders_nhas_response_200 import PostProductOrdersNhasResponse200
from typing import cast



def _get_kwargs(
    *,
    body: PostProductOrdersNhasBody,
    idempotency_key: str,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/nbn/orders/products/nhas",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | PostProductOrdersNhasResponse200 | None:
    if response.status_code == 200:
        response_200 = PostProductOrdersNhasResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | PostProductOrdersNhasResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PostProductOrdersNhasBody,
    idempotency_key: str,

) -> Response[Error | PostProductOrdersNhasResponse200]:
    """ Submit an Order to NBN for a NHAS Product

     NHAS Products include: HFC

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

    Use the Service Qualification API first — the Service Class and the NTD at
    the premises determine which fields this order needs.


    VALIDATION>

    An order is one of four things: a new install (`ntdId` "NEW" with a
    "Standard Install" `appointmentId`), a self-install where nbn delivers the
    NTD (Service Class 23 with `installationWorkforce` "NBN Co Install End
    User", adding the delivery fields), a Service Transfer (adding
    `transferType`, `serviceRef` and `customerAuthorityDate`), or a Connect
    Outstanding (as a transfer, but without `serviceRef` — the previous
    occupant's AVC is unknown).

    Orders are checked against the Service Qualification for the Location
    before they are sent to nbn, so a mistake comes straight back as a 422
    with the reason — no order is created at nbn when an error is found in
    pre-validation. The reasons are:

     - `location_not_serviceable` the Location cannot take a service
     - `wrong_access_technology` the Location is not HFC — use the order endpoint for its access
    technology
     - `ntd_id_required` supply an NTD ID or "NEW"
     - `ntd_must_be_new` the Location has no NTD installed yet, so `ntdId` must be "NEW"
     - `unknown_ntd` no such NTD at this Location
     - `appointment_required` a new NTD needs a "Standard Install" appointment
     - `appointment_not_allowed` an installed NTD needs no technician
     - `transfer_type_invalid` / `transfer_type_unsupported` see the `transferType` field for the
    accepted values
     - `service_ref_required` / `service_ref_not_allowed` only a Service Transfer names the AVC being
    taken over
     - `avc_mismatch` nbn does not report that AVC at this Location — check the AVC
     - `authority_date_required` / `authority_date_invalid` / `authority_date_in_future` /
    `authority_date_expired` the Customer Authority must be dated within the last 45 calendar days
     - `installation_workforce_not_allowed` the NTD is already installed, so there is nothing to install
     - `installation_workforce_invalid` see the `installationWorkforce` field for the accepted values
     - `delivery_details_not_allowed` nbn only delivers an NTD for a Service Class 23 self-install
     - `delivery_details_required` a self-install must say where the NTD goes and who receives it
     - `delivery_address_not_allowed` `deliverToLocation` sends the NTD to the premises, so no address
    is given
     - `delivery_address_required` `deliverToLocation` is false, so the full delivery address is
    required
     - `bandwidth_sku_required` / `bandwidth_sku_not_eligible` / `sla_sku_not_eligible` use the Product
    Qualification APIs for the selectable options
     - `order_reference_required` / `order_reference_invalid` up to 35 characters of letters, numbers,
    underscores, hyphens and periods
     - `informed_consent_required` confirm the End User has given Informed Consent
     - `vlan_mode_invalid` / `uni_vlan_id_required` / `uni_vlan_id_invalid` / `uni_vlan_id_not_allowed`
    `uniVlanId` applies only when `vlanMode` is "Tagged"

    Args:
        idempotency_key (str):
        body (PostProductOrdersNhasBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostProductOrdersNhasResponse200]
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
    body: PostProductOrdersNhasBody,
    idempotency_key: str,

) -> Error | PostProductOrdersNhasResponse200 | None:
    """ Submit an Order to NBN for a NHAS Product

     NHAS Products include: HFC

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

    Use the Service Qualification API first — the Service Class and the NTD at
    the premises determine which fields this order needs.


    VALIDATION>

    An order is one of four things: a new install (`ntdId` "NEW" with a
    "Standard Install" `appointmentId`), a self-install where nbn delivers the
    NTD (Service Class 23 with `installationWorkforce` "NBN Co Install End
    User", adding the delivery fields), a Service Transfer (adding
    `transferType`, `serviceRef` and `customerAuthorityDate`), or a Connect
    Outstanding (as a transfer, but without `serviceRef` — the previous
    occupant's AVC is unknown).

    Orders are checked against the Service Qualification for the Location
    before they are sent to nbn, so a mistake comes straight back as a 422
    with the reason — no order is created at nbn when an error is found in
    pre-validation. The reasons are:

     - `location_not_serviceable` the Location cannot take a service
     - `wrong_access_technology` the Location is not HFC — use the order endpoint for its access
    technology
     - `ntd_id_required` supply an NTD ID or "NEW"
     - `ntd_must_be_new` the Location has no NTD installed yet, so `ntdId` must be "NEW"
     - `unknown_ntd` no such NTD at this Location
     - `appointment_required` a new NTD needs a "Standard Install" appointment
     - `appointment_not_allowed` an installed NTD needs no technician
     - `transfer_type_invalid` / `transfer_type_unsupported` see the `transferType` field for the
    accepted values
     - `service_ref_required` / `service_ref_not_allowed` only a Service Transfer names the AVC being
    taken over
     - `avc_mismatch` nbn does not report that AVC at this Location — check the AVC
     - `authority_date_required` / `authority_date_invalid` / `authority_date_in_future` /
    `authority_date_expired` the Customer Authority must be dated within the last 45 calendar days
     - `installation_workforce_not_allowed` the NTD is already installed, so there is nothing to install
     - `installation_workforce_invalid` see the `installationWorkforce` field for the accepted values
     - `delivery_details_not_allowed` nbn only delivers an NTD for a Service Class 23 self-install
     - `delivery_details_required` a self-install must say where the NTD goes and who receives it
     - `delivery_address_not_allowed` `deliverToLocation` sends the NTD to the premises, so no address
    is given
     - `delivery_address_required` `deliverToLocation` is false, so the full delivery address is
    required
     - `bandwidth_sku_required` / `bandwidth_sku_not_eligible` / `sla_sku_not_eligible` use the Product
    Qualification APIs for the selectable options
     - `order_reference_required` / `order_reference_invalid` up to 35 characters of letters, numbers,
    underscores, hyphens and periods
     - `informed_consent_required` confirm the End User has given Informed Consent
     - `vlan_mode_invalid` / `uni_vlan_id_required` / `uni_vlan_id_invalid` / `uni_vlan_id_not_allowed`
    `uniVlanId` applies only when `vlanMode` is "Tagged"

    Args:
        idempotency_key (str):
        body (PostProductOrdersNhasBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostProductOrdersNhasResponse200
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PostProductOrdersNhasBody,
    idempotency_key: str,

) -> Response[Error | PostProductOrdersNhasResponse200]:
    """ Submit an Order to NBN for a NHAS Product

     NHAS Products include: HFC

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

    Use the Service Qualification API first — the Service Class and the NTD at
    the premises determine which fields this order needs.


    VALIDATION>

    An order is one of four things: a new install (`ntdId` "NEW" with a
    "Standard Install" `appointmentId`), a self-install where nbn delivers the
    NTD (Service Class 23 with `installationWorkforce` "NBN Co Install End
    User", adding the delivery fields), a Service Transfer (adding
    `transferType`, `serviceRef` and `customerAuthorityDate`), or a Connect
    Outstanding (as a transfer, but without `serviceRef` — the previous
    occupant's AVC is unknown).

    Orders are checked against the Service Qualification for the Location
    before they are sent to nbn, so a mistake comes straight back as a 422
    with the reason — no order is created at nbn when an error is found in
    pre-validation. The reasons are:

     - `location_not_serviceable` the Location cannot take a service
     - `wrong_access_technology` the Location is not HFC — use the order endpoint for its access
    technology
     - `ntd_id_required` supply an NTD ID or "NEW"
     - `ntd_must_be_new` the Location has no NTD installed yet, so `ntdId` must be "NEW"
     - `unknown_ntd` no such NTD at this Location
     - `appointment_required` a new NTD needs a "Standard Install" appointment
     - `appointment_not_allowed` an installed NTD needs no technician
     - `transfer_type_invalid` / `transfer_type_unsupported` see the `transferType` field for the
    accepted values
     - `service_ref_required` / `service_ref_not_allowed` only a Service Transfer names the AVC being
    taken over
     - `avc_mismatch` nbn does not report that AVC at this Location — check the AVC
     - `authority_date_required` / `authority_date_invalid` / `authority_date_in_future` /
    `authority_date_expired` the Customer Authority must be dated within the last 45 calendar days
     - `installation_workforce_not_allowed` the NTD is already installed, so there is nothing to install
     - `installation_workforce_invalid` see the `installationWorkforce` field for the accepted values
     - `delivery_details_not_allowed` nbn only delivers an NTD for a Service Class 23 self-install
     - `delivery_details_required` a self-install must say where the NTD goes and who receives it
     - `delivery_address_not_allowed` `deliverToLocation` sends the NTD to the premises, so no address
    is given
     - `delivery_address_required` `deliverToLocation` is false, so the full delivery address is
    required
     - `bandwidth_sku_required` / `bandwidth_sku_not_eligible` / `sla_sku_not_eligible` use the Product
    Qualification APIs for the selectable options
     - `order_reference_required` / `order_reference_invalid` up to 35 characters of letters, numbers,
    underscores, hyphens and periods
     - `informed_consent_required` confirm the End User has given Informed Consent
     - `vlan_mode_invalid` / `uni_vlan_id_required` / `uni_vlan_id_invalid` / `uni_vlan_id_not_allowed`
    `uniVlanId` applies only when `vlanMode` is "Tagged"

    Args:
        idempotency_key (str):
        body (PostProductOrdersNhasBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostProductOrdersNhasResponse200]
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
    body: PostProductOrdersNhasBody,
    idempotency_key: str,

) -> Error | PostProductOrdersNhasResponse200 | None:
    """ Submit an Order to NBN for a NHAS Product

     NHAS Products include: HFC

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

    Use the Service Qualification API first — the Service Class and the NTD at
    the premises determine which fields this order needs.


    VALIDATION>

    An order is one of four things: a new install (`ntdId` "NEW" with a
    "Standard Install" `appointmentId`), a self-install where nbn delivers the
    NTD (Service Class 23 with `installationWorkforce` "NBN Co Install End
    User", adding the delivery fields), a Service Transfer (adding
    `transferType`, `serviceRef` and `customerAuthorityDate`), or a Connect
    Outstanding (as a transfer, but without `serviceRef` — the previous
    occupant's AVC is unknown).

    Orders are checked against the Service Qualification for the Location
    before they are sent to nbn, so a mistake comes straight back as a 422
    with the reason — no order is created at nbn when an error is found in
    pre-validation. The reasons are:

     - `location_not_serviceable` the Location cannot take a service
     - `wrong_access_technology` the Location is not HFC — use the order endpoint for its access
    technology
     - `ntd_id_required` supply an NTD ID or "NEW"
     - `ntd_must_be_new` the Location has no NTD installed yet, so `ntdId` must be "NEW"
     - `unknown_ntd` no such NTD at this Location
     - `appointment_required` a new NTD needs a "Standard Install" appointment
     - `appointment_not_allowed` an installed NTD needs no technician
     - `transfer_type_invalid` / `transfer_type_unsupported` see the `transferType` field for the
    accepted values
     - `service_ref_required` / `service_ref_not_allowed` only a Service Transfer names the AVC being
    taken over
     - `avc_mismatch` nbn does not report that AVC at this Location — check the AVC
     - `authority_date_required` / `authority_date_invalid` / `authority_date_in_future` /
    `authority_date_expired` the Customer Authority must be dated within the last 45 calendar days
     - `installation_workforce_not_allowed` the NTD is already installed, so there is nothing to install
     - `installation_workforce_invalid` see the `installationWorkforce` field for the accepted values
     - `delivery_details_not_allowed` nbn only delivers an NTD for a Service Class 23 self-install
     - `delivery_details_required` a self-install must say where the NTD goes and who receives it
     - `delivery_address_not_allowed` `deliverToLocation` sends the NTD to the premises, so no address
    is given
     - `delivery_address_required` `deliverToLocation` is false, so the full delivery address is
    required
     - `bandwidth_sku_required` / `bandwidth_sku_not_eligible` / `sla_sku_not_eligible` use the Product
    Qualification APIs for the selectable options
     - `order_reference_required` / `order_reference_invalid` up to 35 characters of letters, numbers,
    underscores, hyphens and periods
     - `informed_consent_required` confirm the End User has given Informed Consent
     - `vlan_mode_invalid` / `uni_vlan_id_required` / `uni_vlan_id_invalid` / `uni_vlan_id_not_allowed`
    `uniVlanId` applies only when `vlanMode` is "Tagged"

    Args:
        idempotency_key (str):
        body (PostProductOrdersNhasBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostProductOrdersNhasResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
