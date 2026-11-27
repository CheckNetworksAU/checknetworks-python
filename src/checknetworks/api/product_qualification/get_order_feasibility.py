from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_order_feasibility_from_port_id import check_get_order_feasibility_from_port_id
from ...models.get_order_feasibility_from_port_id import GetOrderFeasibilityFromPortId
from ...models.get_order_feasibility_installation_workforce import check_get_order_feasibility_installation_workforce
from ...models.get_order_feasibility_installation_workforce import GetOrderFeasibilityInstallationWorkforce
from ...models.get_order_feasibility_overlap_period import check_get_order_feasibility_overlap_period
from ...models.get_order_feasibility_overlap_period import GetOrderFeasibilityOverlapPeriod
from ...models.get_order_feasibility_response_200 import GetOrderFeasibilityResponse200
from ...models.get_order_feasibility_transfer_type import check_get_order_feasibility_transfer_type
from ...models.get_order_feasibility_transfer_type import GetOrderFeasibilityTransferType
from ...models.get_order_feasibility_unid_port_id import check_get_order_feasibility_unid_port_id
from ...models.get_order_feasibility_unid_port_id import GetOrderFeasibilityUnidPortId
from ...models.get_order_feasibility_vlan_mode import check_get_order_feasibility_vlan_mode
from ...models.get_order_feasibility_vlan_mode import GetOrderFeasibilityVlanMode
from ...types import UNSET, Unset
from typing import cast
import datetime



def _get_kwargs(
    *,
    loc_id: str,
    bandwidth_product_sku: str,
    restoration_sla_sku: str | Unset = 'NBN-SLA-TC4-STD',
    unid_port_id: GetOrderFeasibilityUnidPortId | Unset = UNSET,
    copper_pair_id: str | Unset = UNSET,
    pots_interconnect: str | Unset = UNSET,
    install_option_central_splitter: bool | Unset = UNSET,
    appointment_id: str | Unset = UNSET,
    priority_assist: bool | Unset = UNSET,
    end_user: str | Unset = UNSET,
    installation_workforce: GetOrderFeasibilityInstallationWorkforce | Unset = UNSET,
    transfer_type: GetOrderFeasibilityTransferType | Unset = UNSET,
    service_ref: str | Unset = UNSET,
    customer_authority_date: datetime.date | Unset = UNSET,
    overlap_period: GetOrderFeasibilityOverlapPeriod | Unset = UNSET,
    from_port_id: GetOrderFeasibilityFromPortId | Unset = UNSET,
    vlan_mode: GetOrderFeasibilityVlanMode | Unset = UNSET,
    uni_vlan_id: int | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["locId"] = loc_id

    params["bandwidthProductSku"] = bandwidth_product_sku

    params["restorationSlaSku"] = restoration_sla_sku

    json_unid_port_id: str | Unset = UNSET
    if not isinstance(unid_port_id, Unset):
        json_unid_port_id = unid_port_id

    params["unidPortId"] = json_unid_port_id

    params["copperPairId"] = copper_pair_id

    params["potsInterconnect"] = pots_interconnect

    params["installOptionCentralSplitter"] = install_option_central_splitter

    params["appointmentId"] = appointment_id

    params["priorityAssist"] = priority_assist

    params["endUser"] = end_user

    json_installation_workforce: str | Unset = UNSET
    if not isinstance(installation_workforce, Unset):
        json_installation_workforce = installation_workforce

    params["installationWorkforce"] = json_installation_workforce

    json_transfer_type: str | Unset = UNSET
    if not isinstance(transfer_type, Unset):
        json_transfer_type = transfer_type

    params["transferType"] = json_transfer_type

    params["serviceRef"] = service_ref

    json_customer_authority_date: str | Unset = UNSET
    if not isinstance(customer_authority_date, Unset):
        json_customer_authority_date = customer_authority_date.isoformat()
    params["customerAuthorityDate"] = json_customer_authority_date

    json_overlap_period: str | Unset = UNSET
    if not isinstance(overlap_period, Unset):
        json_overlap_period = overlap_period

    params["overlapPeriod"] = json_overlap_period

    json_from_port_id: str | Unset = UNSET
    if not isinstance(from_port_id, Unset):
        json_from_port_id = from_port_id

    params["fromPortId"] = json_from_port_id

    json_vlan_mode: str | Unset = UNSET
    if not isinstance(vlan_mode, Unset):
        json_vlan_mode = vlan_mode

    params["vlanMode"] = json_vlan_mode

    params["uniVlanId"] = uni_vlan_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/nbn/product_qualification/order_feasibility",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GetOrderFeasibilityResponse200 | None:
    if response.status_code == 200:
        response_200 = GetOrderFeasibilityResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GetOrderFeasibilityResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    loc_id: str,
    bandwidth_product_sku: str,
    restoration_sla_sku: str | Unset = 'NBN-SLA-TC4-STD',
    unid_port_id: GetOrderFeasibilityUnidPortId | Unset = UNSET,
    copper_pair_id: str | Unset = UNSET,
    pots_interconnect: str | Unset = UNSET,
    install_option_central_splitter: bool | Unset = UNSET,
    appointment_id: str | Unset = UNSET,
    priority_assist: bool | Unset = UNSET,
    end_user: str | Unset = UNSET,
    installation_workforce: GetOrderFeasibilityInstallationWorkforce | Unset = UNSET,
    transfer_type: GetOrderFeasibilityTransferType | Unset = UNSET,
    service_ref: str | Unset = UNSET,
    customer_authority_date: datetime.date | Unset = UNSET,
    overlap_period: GetOrderFeasibilityOverlapPeriod | Unset = UNSET,
    from_port_id: GetOrderFeasibilityFromPortId | Unset = UNSET,
    vlan_mode: GetOrderFeasibilityVlanMode | Unset = UNSET,
    uni_vlan_id: int | Unset = UNSET,

) -> Response[Error | GetOrderFeasibilityResponse200]:
    """ Feasibility of a Product Connect Order

     >**Required Scope(s):** data:read

    NBN will analyse and evaluate a 'Connect' order without reserving or committing any services or
    resources.  Other order types, such as 'Amend', 'Modify', 'Disconnect' and 'Service Transfer' are
    not supported.
    Pass the order you intend to place as query parameters: the Connect order's fields for the
    location's technology, without `orderReference` and `ntdId`. No order is created.

    The following Primary Access Technologies are supported:
     - Fibre
     - FTTB
     - FTTN
     - FTTC
     - Wireless
     - Satellite

    These technologies are not supported, and are refused with a 422:
     - HFC
     - Enterprise Ethernet

    Args:
        loc_id (str):
        bandwidth_product_sku (str):
        restoration_sla_sku (str | Unset):  Default: 'NBN-SLA-TC4-STD'.
        unid_port_id (GetOrderFeasibilityUnidPortId | Unset):
        copper_pair_id (str | Unset):
        pots_interconnect (str | Unset):
        install_option_central_splitter (bool | Unset):
        appointment_id (str | Unset):
        priority_assist (bool | Unset):
        end_user (str | Unset):
        installation_workforce (GetOrderFeasibilityInstallationWorkforce | Unset):
        transfer_type (GetOrderFeasibilityTransferType | Unset):
        service_ref (str | Unset):
        customer_authority_date (datetime.date | Unset):
        overlap_period (GetOrderFeasibilityOverlapPeriod | Unset):
        from_port_id (GetOrderFeasibilityFromPortId | Unset):
        vlan_mode (GetOrderFeasibilityVlanMode | Unset):
        uni_vlan_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetOrderFeasibilityResponse200]
     """


    kwargs = _get_kwargs(
        loc_id=loc_id,
bandwidth_product_sku=bandwidth_product_sku,
restoration_sla_sku=restoration_sla_sku,
unid_port_id=unid_port_id,
copper_pair_id=copper_pair_id,
pots_interconnect=pots_interconnect,
install_option_central_splitter=install_option_central_splitter,
appointment_id=appointment_id,
priority_assist=priority_assist,
end_user=end_user,
installation_workforce=installation_workforce,
transfer_type=transfer_type,
service_ref=service_ref,
customer_authority_date=customer_authority_date,
overlap_period=overlap_period,
from_port_id=from_port_id,
vlan_mode=vlan_mode,
uni_vlan_id=uni_vlan_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    loc_id: str,
    bandwidth_product_sku: str,
    restoration_sla_sku: str | Unset = 'NBN-SLA-TC4-STD',
    unid_port_id: GetOrderFeasibilityUnidPortId | Unset = UNSET,
    copper_pair_id: str | Unset = UNSET,
    pots_interconnect: str | Unset = UNSET,
    install_option_central_splitter: bool | Unset = UNSET,
    appointment_id: str | Unset = UNSET,
    priority_assist: bool | Unset = UNSET,
    end_user: str | Unset = UNSET,
    installation_workforce: GetOrderFeasibilityInstallationWorkforce | Unset = UNSET,
    transfer_type: GetOrderFeasibilityTransferType | Unset = UNSET,
    service_ref: str | Unset = UNSET,
    customer_authority_date: datetime.date | Unset = UNSET,
    overlap_period: GetOrderFeasibilityOverlapPeriod | Unset = UNSET,
    from_port_id: GetOrderFeasibilityFromPortId | Unset = UNSET,
    vlan_mode: GetOrderFeasibilityVlanMode | Unset = UNSET,
    uni_vlan_id: int | Unset = UNSET,

) -> Error | GetOrderFeasibilityResponse200 | None:
    """ Feasibility of a Product Connect Order

     >**Required Scope(s):** data:read

    NBN will analyse and evaluate a 'Connect' order without reserving or committing any services or
    resources.  Other order types, such as 'Amend', 'Modify', 'Disconnect' and 'Service Transfer' are
    not supported.
    Pass the order you intend to place as query parameters: the Connect order's fields for the
    location's technology, without `orderReference` and `ntdId`. No order is created.

    The following Primary Access Technologies are supported:
     - Fibre
     - FTTB
     - FTTN
     - FTTC
     - Wireless
     - Satellite

    These technologies are not supported, and are refused with a 422:
     - HFC
     - Enterprise Ethernet

    Args:
        loc_id (str):
        bandwidth_product_sku (str):
        restoration_sla_sku (str | Unset):  Default: 'NBN-SLA-TC4-STD'.
        unid_port_id (GetOrderFeasibilityUnidPortId | Unset):
        copper_pair_id (str | Unset):
        pots_interconnect (str | Unset):
        install_option_central_splitter (bool | Unset):
        appointment_id (str | Unset):
        priority_assist (bool | Unset):
        end_user (str | Unset):
        installation_workforce (GetOrderFeasibilityInstallationWorkforce | Unset):
        transfer_type (GetOrderFeasibilityTransferType | Unset):
        service_ref (str | Unset):
        customer_authority_date (datetime.date | Unset):
        overlap_period (GetOrderFeasibilityOverlapPeriod | Unset):
        from_port_id (GetOrderFeasibilityFromPortId | Unset):
        vlan_mode (GetOrderFeasibilityVlanMode | Unset):
        uni_vlan_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetOrderFeasibilityResponse200
     """


    return sync_detailed(
        client=client,
loc_id=loc_id,
bandwidth_product_sku=bandwidth_product_sku,
restoration_sla_sku=restoration_sla_sku,
unid_port_id=unid_port_id,
copper_pair_id=copper_pair_id,
pots_interconnect=pots_interconnect,
install_option_central_splitter=install_option_central_splitter,
appointment_id=appointment_id,
priority_assist=priority_assist,
end_user=end_user,
installation_workforce=installation_workforce,
transfer_type=transfer_type,
service_ref=service_ref,
customer_authority_date=customer_authority_date,
overlap_period=overlap_period,
from_port_id=from_port_id,
vlan_mode=vlan_mode,
uni_vlan_id=uni_vlan_id,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    loc_id: str,
    bandwidth_product_sku: str,
    restoration_sla_sku: str | Unset = 'NBN-SLA-TC4-STD',
    unid_port_id: GetOrderFeasibilityUnidPortId | Unset = UNSET,
    copper_pair_id: str | Unset = UNSET,
    pots_interconnect: str | Unset = UNSET,
    install_option_central_splitter: bool | Unset = UNSET,
    appointment_id: str | Unset = UNSET,
    priority_assist: bool | Unset = UNSET,
    end_user: str | Unset = UNSET,
    installation_workforce: GetOrderFeasibilityInstallationWorkforce | Unset = UNSET,
    transfer_type: GetOrderFeasibilityTransferType | Unset = UNSET,
    service_ref: str | Unset = UNSET,
    customer_authority_date: datetime.date | Unset = UNSET,
    overlap_period: GetOrderFeasibilityOverlapPeriod | Unset = UNSET,
    from_port_id: GetOrderFeasibilityFromPortId | Unset = UNSET,
    vlan_mode: GetOrderFeasibilityVlanMode | Unset = UNSET,
    uni_vlan_id: int | Unset = UNSET,

) -> Response[Error | GetOrderFeasibilityResponse200]:
    """ Feasibility of a Product Connect Order

     >**Required Scope(s):** data:read

    NBN will analyse and evaluate a 'Connect' order without reserving or committing any services or
    resources.  Other order types, such as 'Amend', 'Modify', 'Disconnect' and 'Service Transfer' are
    not supported.
    Pass the order you intend to place as query parameters: the Connect order's fields for the
    location's technology, without `orderReference` and `ntdId`. No order is created.

    The following Primary Access Technologies are supported:
     - Fibre
     - FTTB
     - FTTN
     - FTTC
     - Wireless
     - Satellite

    These technologies are not supported, and are refused with a 422:
     - HFC
     - Enterprise Ethernet

    Args:
        loc_id (str):
        bandwidth_product_sku (str):
        restoration_sla_sku (str | Unset):  Default: 'NBN-SLA-TC4-STD'.
        unid_port_id (GetOrderFeasibilityUnidPortId | Unset):
        copper_pair_id (str | Unset):
        pots_interconnect (str | Unset):
        install_option_central_splitter (bool | Unset):
        appointment_id (str | Unset):
        priority_assist (bool | Unset):
        end_user (str | Unset):
        installation_workforce (GetOrderFeasibilityInstallationWorkforce | Unset):
        transfer_type (GetOrderFeasibilityTransferType | Unset):
        service_ref (str | Unset):
        customer_authority_date (datetime.date | Unset):
        overlap_period (GetOrderFeasibilityOverlapPeriod | Unset):
        from_port_id (GetOrderFeasibilityFromPortId | Unset):
        vlan_mode (GetOrderFeasibilityVlanMode | Unset):
        uni_vlan_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetOrderFeasibilityResponse200]
     """


    kwargs = _get_kwargs(
        loc_id=loc_id,
bandwidth_product_sku=bandwidth_product_sku,
restoration_sla_sku=restoration_sla_sku,
unid_port_id=unid_port_id,
copper_pair_id=copper_pair_id,
pots_interconnect=pots_interconnect,
install_option_central_splitter=install_option_central_splitter,
appointment_id=appointment_id,
priority_assist=priority_assist,
end_user=end_user,
installation_workforce=installation_workforce,
transfer_type=transfer_type,
service_ref=service_ref,
customer_authority_date=customer_authority_date,
overlap_period=overlap_period,
from_port_id=from_port_id,
vlan_mode=vlan_mode,
uni_vlan_id=uni_vlan_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    loc_id: str,
    bandwidth_product_sku: str,
    restoration_sla_sku: str | Unset = 'NBN-SLA-TC4-STD',
    unid_port_id: GetOrderFeasibilityUnidPortId | Unset = UNSET,
    copper_pair_id: str | Unset = UNSET,
    pots_interconnect: str | Unset = UNSET,
    install_option_central_splitter: bool | Unset = UNSET,
    appointment_id: str | Unset = UNSET,
    priority_assist: bool | Unset = UNSET,
    end_user: str | Unset = UNSET,
    installation_workforce: GetOrderFeasibilityInstallationWorkforce | Unset = UNSET,
    transfer_type: GetOrderFeasibilityTransferType | Unset = UNSET,
    service_ref: str | Unset = UNSET,
    customer_authority_date: datetime.date | Unset = UNSET,
    overlap_period: GetOrderFeasibilityOverlapPeriod | Unset = UNSET,
    from_port_id: GetOrderFeasibilityFromPortId | Unset = UNSET,
    vlan_mode: GetOrderFeasibilityVlanMode | Unset = UNSET,
    uni_vlan_id: int | Unset = UNSET,

) -> Error | GetOrderFeasibilityResponse200 | None:
    """ Feasibility of a Product Connect Order

     >**Required Scope(s):** data:read

    NBN will analyse and evaluate a 'Connect' order without reserving or committing any services or
    resources.  Other order types, such as 'Amend', 'Modify', 'Disconnect' and 'Service Transfer' are
    not supported.
    Pass the order you intend to place as query parameters: the Connect order's fields for the
    location's technology, without `orderReference` and `ntdId`. No order is created.

    The following Primary Access Technologies are supported:
     - Fibre
     - FTTB
     - FTTN
     - FTTC
     - Wireless
     - Satellite

    These technologies are not supported, and are refused with a 422:
     - HFC
     - Enterprise Ethernet

    Args:
        loc_id (str):
        bandwidth_product_sku (str):
        restoration_sla_sku (str | Unset):  Default: 'NBN-SLA-TC4-STD'.
        unid_port_id (GetOrderFeasibilityUnidPortId | Unset):
        copper_pair_id (str | Unset):
        pots_interconnect (str | Unset):
        install_option_central_splitter (bool | Unset):
        appointment_id (str | Unset):
        priority_assist (bool | Unset):
        end_user (str | Unset):
        installation_workforce (GetOrderFeasibilityInstallationWorkforce | Unset):
        transfer_type (GetOrderFeasibilityTransferType | Unset):
        service_ref (str | Unset):
        customer_authority_date (datetime.date | Unset):
        overlap_period (GetOrderFeasibilityOverlapPeriod | Unset):
        from_port_id (GetOrderFeasibilityFromPortId | Unset):
        vlan_mode (GetOrderFeasibilityVlanMode | Unset):
        uni_vlan_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetOrderFeasibilityResponse200
     """


    return (await asyncio_detailed(
        client=client,
loc_id=loc_id,
bandwidth_product_sku=bandwidth_product_sku,
restoration_sla_sku=restoration_sla_sku,
unid_port_id=unid_port_id,
copper_pair_id=copper_pair_id,
pots_interconnect=pots_interconnect,
install_option_central_splitter=install_option_central_splitter,
appointment_id=appointment_id,
priority_assist=priority_assist,
end_user=end_user,
installation_workforce=installation_workforce,
transfer_type=transfer_type,
service_ref=service_ref,
customer_authority_date=customer_authority_date,
overlap_period=overlap_period,
from_port_id=from_port_id,
vlan_mode=vlan_mode,
uni_vlan_id=uni_vlan_id,

    )).parsed
