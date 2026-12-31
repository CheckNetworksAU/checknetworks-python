from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_order_ipv_4_type import check_data_order_ipv_4_type
from ..models.data_order_ipv_4_type import DataOrderIpv4Type
from ..models.data_order_network import check_data_order_network
from ..models.data_order_network import DataOrderNetwork
from ..models.data_order_ntd_type_type_1 import check_data_order_ntd_type_type_1
from ..models.data_order_ntd_type_type_1 import DataOrderNtdTypeType1
from ..models.data_order_ntd_type_type_2_type_1 import check_data_order_ntd_type_type_2_type_1
from ..models.data_order_ntd_type_type_2_type_1 import DataOrderNtdTypeType2Type1
from ..models.data_order_ntd_type_type_3_type_1 import check_data_order_ntd_type_type_3_type_1
from ..models.data_order_ntd_type_type_3_type_1 import DataOrderNtdTypeType3Type1
from ..models.data_order_routed_prefixes_item import check_data_order_routed_prefixes_item
from ..models.data_order_routed_prefixes_item import DataOrderRoutedPrefixesItem
from ..models.data_order_status import check_data_order_status
from ..models.data_order_status import DataOrderStatus
from ..models.data_order_type import check_data_order_type
from ..models.data_order_type import DataOrderType
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.data_order_action_required_type_0 import DataOrderActionRequiredType0
  from ..models.data_order_addons_item import DataOrderAddonsItem
  from ..models.data_order_contacts_type_0_item import DataOrderContactsType0Item
  from ..models.data_order_events_item import DataOrderEventsItem
  from ..models.data_order_plan_type_0 import DataOrderPlanType0
  from ..models.data_order_price_type_0 import DataOrderPriceType0
  from ..models.data_service import DataService
  from ..models.transfer_authority import TransferAuthority





T = TypeVar("T", bound="DataOrder")



@_attrs_define
class DataOrder:
    """ An order for a data service, in carrier-agnostic form.

        Attributes:
            id (str | Unset): The order ID. This is the carrier's ID, or a Check Networks PND for an order the carrier does
                not have yet. That is an order waiting for your provisioning request, appointment or port (see
                `actionRequired`), or an NBN order awaiting Check Networks validation (see `statusReason`). The PND keeps
                finding the order after the carrier gives it an ID. Example: ORD010258996360.
            href (str | Unset): Link to this order on the Check Networks API.
            type_ (DataOrderType | Unset): What the order does. Example: Connect.
            status (DataOrderStatus | Unset): Where the order has got to. "InProgress" covers everything still moving,
                including an order awaiting an appointment. Example: InProgress.
            status_reason (None | str | Unset): Why a failed order failed. For an InProgress NBN order that NBN could not
                accept as Check Networks sent it, this is "Awaiting Check Networks validation". The fault is ours and nothing is
                needed from you. We correct and resubmit the order. It ends Failed only if we cannot place it. For an order
                waiting for you, this says what it needs (see `actionRequired`). Null otherwise.
            action_required (DataOrderActionRequiredType0 | None | Unset): What an order waiting for you needs, or null.
                Nothing has been sent to the carrier. Answer an appointment or port with `PATCH /data/orders/{orderId}`, and a
                provisioning request with the provisioning call for the order.
            preferred_appointment_date (datetime.date | None | Unset): The first day you would like a technician, as you
                placed the order.
            network (DataOrderNetwork | Unset): The network delivering the service. Example: nbn.
            location_id (str | Unset): The premises the order is for, as a LOC or OPC id. Example: LOC000079427928.
            order_reference (None | str | Unset): Your own reference, as you sent it when you placed the order.
            sales_reference (None | str | Unset): The same value as `orderReference`, the order's sales reference.
            bandwidth_product_sku (None | str | Unset): The bandwidth product ordered.
            service_id (None | str | Unset): The service the order produced (AVC # or OVC #), once the carrier has assigned
                one.
            appointment_id (None | str | Unset): The appointment attached to this order, if any.
            tags (list[str] | Unset): Your own tags on the order, as you sent them with `POST /data/orders`. They carry over
                to the service the order builds. Example: ['Site 12'].
            ordered_at (datetime.datetime | Unset): When the order was placed.
            completed_at (datetime.datetime | None | Unset): When the order completed.
            brand (None | Unset | UUID): The brand it belongs to, by its id from `GET /brands`. Null when it belongs to no
                brand. Example: 0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10.
            end_user (None | str | Unset): The end user the order is for, by its public number, or null. Example: 100042.
            end_user_name (None | str | Unset): That end user's name, or null. Example: Acme Pty Ltd.
            end_user_type (None | str | Unset): What the carrier was told the premises is. Example: Residential.
            ntd_type (DataOrderNtdTypeType1 | DataOrderNtdTypeType2Type1 | DataOrderNtdTypeType3Type1 | None | Unset): The
                type of the new NTD the order asks nbn to install, or null for nbn's default or an order that installs none.
                Example: 4_PORT.
            transfer_authority (None | TransferAuthority | Unset): Who authorised the transfer and how you checked them, as
                sent with the order. Null for an order that is not a transfer, or one placed before we recorded it.
            address (None | str | Unset): The premises as qualified, or null where we hold no address for the location.
                Example: 1 Example Street, Brisbane City QLD 4000.
            poi (None | str | Unset): The Point of Interconnect the service is delivered through. Example: 4BRS.
            plan (DataOrderPlanType0 | None | Unset):
            restoration_sla_sku (None | str | Unset): The restoration SLA ordered, for NBN. Null for the standard one.
            addons (list[DataOrderAddonsItem] | Unset): The add-ons sold with the service.
            static_ip (bool | Unset): Whether a static IPv4 address was ordered.
            ipv_4_type (DataOrderIpv4Type | Unset): The IPv4 type ordered: `cgnat`, `dynamic` (public) or `static`. A
                service ordered with `dynamic` starts on CGNAT and changes once we approve it; `ipv4Request` on the service says
                where that stands. Example: cgnat.
            routed_prefixes (list[DataOrderRoutedPrefixesItem] | Unset): The routed IPv4 blocks ordered with it, by prefix
                length, largest block first. They are added, and their monthly charges start, once the service is live; where
                they take it to 16 or more extra addresses they wait for our approval then. The service's `routedPrefixes` then
                lists them. Example: [29].
            routed_prefix_justification (None | str | Unset): What the routed IPv4 is for, as given with the order.
            ipv6 (bool | None | Unset): Whether IPv6 was ordered. Null where the order does not say.
            price (DataOrderPriceType0 | None | Unset): The monthly charge and the one-off charges the order will start. It
                adds the plan and each add-on times its quantity, at your prices. Null for a key without `billing:read`, or
                where the plan is not priced for you.
            contacts (list[DataOrderContactsType0Item] | None | Unset): The contacts given for the install. Null where the
                order holds none.
            customer_required_date (datetime.date | None | Unset): The carrier's customer required date, where it has one.
            events (list[DataOrderEventsItem] | Unset): The order's timeline, oldest first. It holds the order's state
                changes, the carrier's progress and appointment updates, and its notes.
            created_by (None | str | Unset): Who placed the order. It is the portal user's name, or the name of the
                API key that placed it through `POST /data/orders`. Null where we hold
                neither, as for an API order placed before 21 Nov 2026.
            service (DataService | None | Unset): Present only with `expand=service`. It is the service the order is for, in
                the shape of the service list (`GET /data/services`), or null before there is one.
     """

    id: str | Unset = UNSET
    href: str | Unset = UNSET
    type_: DataOrderType | Unset = UNSET
    status: DataOrderStatus | Unset = UNSET
    status_reason: None | str | Unset = UNSET
    action_required: DataOrderActionRequiredType0 | None | Unset = UNSET
    preferred_appointment_date: datetime.date | None | Unset = UNSET
    network: DataOrderNetwork | Unset = UNSET
    location_id: str | Unset = UNSET
    order_reference: None | str | Unset = UNSET
    sales_reference: None | str | Unset = UNSET
    bandwidth_product_sku: None | str | Unset = UNSET
    service_id: None | str | Unset = UNSET
    appointment_id: None | str | Unset = UNSET
    tags: list[str] | Unset = UNSET
    ordered_at: datetime.datetime | Unset = UNSET
    completed_at: datetime.datetime | None | Unset = UNSET
    brand: None | Unset | UUID = UNSET
    end_user: None | str | Unset = UNSET
    end_user_name: None | str | Unset = UNSET
    end_user_type: None | str | Unset = UNSET
    ntd_type: DataOrderNtdTypeType1 | DataOrderNtdTypeType2Type1 | DataOrderNtdTypeType3Type1 | None | Unset = UNSET
    transfer_authority: None | TransferAuthority | Unset = UNSET
    address: None | str | Unset = UNSET
    poi: None | str | Unset = UNSET
    plan: DataOrderPlanType0 | None | Unset = UNSET
    restoration_sla_sku: None | str | Unset = UNSET
    addons: list[DataOrderAddonsItem] | Unset = UNSET
    static_ip: bool | Unset = UNSET
    ipv_4_type: DataOrderIpv4Type | Unset = UNSET
    routed_prefixes: list[DataOrderRoutedPrefixesItem] | Unset = UNSET
    routed_prefix_justification: None | str | Unset = UNSET
    ipv6: bool | None | Unset = UNSET
    price: DataOrderPriceType0 | None | Unset = UNSET
    contacts: list[DataOrderContactsType0Item] | None | Unset = UNSET
    customer_required_date: datetime.date | None | Unset = UNSET
    events: list[DataOrderEventsItem] | Unset = UNSET
    created_by: None | str | Unset = UNSET
    service: DataService | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.data_order_action_required_type_0 import DataOrderActionRequiredType0 # noqa: PLC0415
        from ..models.data_order_addons_item import DataOrderAddonsItem # noqa: PLC0415
        from ..models.data_order_contacts_type_0_item import DataOrderContactsType0Item # noqa: PLC0415
        from ..models.data_order_events_item import DataOrderEventsItem # noqa: PLC0415
        from ..models.data_order_plan_type_0 import DataOrderPlanType0 # noqa: PLC0415
        from ..models.data_order_price_type_0 import DataOrderPriceType0 # noqa: PLC0415
        from ..models.data_service import DataService # noqa: PLC0415
        from ..models.transfer_authority import TransferAuthority # noqa: PLC0415
        id = self.id

        href = self.href

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        status_reason: None | str | Unset
        if isinstance(self.status_reason, Unset):
            status_reason = UNSET
        else:
            status_reason = self.status_reason

        action_required: dict[str, Any] | None | Unset
        if isinstance(self.action_required, Unset):
            action_required = UNSET
        elif isinstance(self.action_required, DataOrderActionRequiredType0):
            action_required = self.action_required.to_dict()
        else:
            action_required = self.action_required

        preferred_appointment_date: None | str | Unset
        if isinstance(self.preferred_appointment_date, Unset):
            preferred_appointment_date = UNSET
        elif isinstance(self.preferred_appointment_date, datetime.date):
            preferred_appointment_date = self.preferred_appointment_date.isoformat()
        else:
            preferred_appointment_date = self.preferred_appointment_date

        network: str | Unset = UNSET
        if not isinstance(self.network, Unset):
            network = self.network


        location_id = self.location_id

        order_reference: None | str | Unset
        if isinstance(self.order_reference, Unset):
            order_reference = UNSET
        else:
            order_reference = self.order_reference

        sales_reference: None | str | Unset
        if isinstance(self.sales_reference, Unset):
            sales_reference = UNSET
        else:
            sales_reference = self.sales_reference

        bandwidth_product_sku: None | str | Unset
        if isinstance(self.bandwidth_product_sku, Unset):
            bandwidth_product_sku = UNSET
        else:
            bandwidth_product_sku = self.bandwidth_product_sku

        service_id: None | str | Unset
        if isinstance(self.service_id, Unset):
            service_id = UNSET
        else:
            service_id = self.service_id

        appointment_id: None | str | Unset
        if isinstance(self.appointment_id, Unset):
            appointment_id = UNSET
        else:
            appointment_id = self.appointment_id

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags



        ordered_at: str | Unset = UNSET
        if not isinstance(self.ordered_at, Unset):
            ordered_at = self.ordered_at.isoformat()

        completed_at: None | str | Unset
        if isinstance(self.completed_at, Unset):
            completed_at = UNSET
        elif isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        brand: None | str | Unset
        if isinstance(self.brand, Unset):
            brand = UNSET
        elif isinstance(self.brand, UUID):
            brand = str(self.brand)
        else:
            brand = self.brand

        end_user: None | str | Unset
        if isinstance(self.end_user, Unset):
            end_user = UNSET
        else:
            end_user = self.end_user

        end_user_name: None | str | Unset
        if isinstance(self.end_user_name, Unset):
            end_user_name = UNSET
        else:
            end_user_name = self.end_user_name

        end_user_type: None | str | Unset
        if isinstance(self.end_user_type, Unset):
            end_user_type = UNSET
        else:
            end_user_type = self.end_user_type

        ntd_type: None | str | Unset
        if isinstance(self.ntd_type, Unset):
            ntd_type = UNSET
        elif isinstance(self.ntd_type, str):
            ntd_type = self.ntd_type
        elif isinstance(self.ntd_type, str):
            ntd_type = self.ntd_type
        elif isinstance(self.ntd_type, str):
            ntd_type = self.ntd_type
        else:
            ntd_type = self.ntd_type

        transfer_authority: dict[str, Any] | None | Unset
        if isinstance(self.transfer_authority, Unset):
            transfer_authority = UNSET
        elif isinstance(self.transfer_authority, TransferAuthority):
            transfer_authority = self.transfer_authority.to_dict()
        else:
            transfer_authority = self.transfer_authority

        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        poi: None | str | Unset
        if isinstance(self.poi, Unset):
            poi = UNSET
        else:
            poi = self.poi

        plan: dict[str, Any] | None | Unset
        if isinstance(self.plan, Unset):
            plan = UNSET
        elif isinstance(self.plan, DataOrderPlanType0):
            plan = self.plan.to_dict()
        else:
            plan = self.plan

        restoration_sla_sku: None | str | Unset
        if isinstance(self.restoration_sla_sku, Unset):
            restoration_sla_sku = UNSET
        else:
            restoration_sla_sku = self.restoration_sla_sku

        addons: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.addons, Unset):
            addons = []
            for addons_item_data in self.addons:
                addons_item = addons_item_data.to_dict()
                addons.append(addons_item)



        static_ip = self.static_ip

        ipv_4_type: str | Unset = UNSET
        if not isinstance(self.ipv_4_type, Unset):
            ipv_4_type = self.ipv_4_type


        routed_prefixes: list[int] | Unset = UNSET
        if not isinstance(self.routed_prefixes, Unset):
            routed_prefixes = []
            for routed_prefixes_item_data in self.routed_prefixes:
                routed_prefixes_item: int = routed_prefixes_item_data
                routed_prefixes.append(routed_prefixes_item)



        routed_prefix_justification: None | str | Unset
        if isinstance(self.routed_prefix_justification, Unset):
            routed_prefix_justification = UNSET
        else:
            routed_prefix_justification = self.routed_prefix_justification

        ipv6: bool | None | Unset
        if isinstance(self.ipv6, Unset):
            ipv6 = UNSET
        else:
            ipv6 = self.ipv6

        price: dict[str, Any] | None | Unset
        if isinstance(self.price, Unset):
            price = UNSET
        elif isinstance(self.price, DataOrderPriceType0):
            price = self.price.to_dict()
        else:
            price = self.price

        contacts: list[dict[str, Any]] | None | Unset
        if isinstance(self.contacts, Unset):
            contacts = UNSET
        elif isinstance(self.contacts, list):
            contacts = []
            for contacts_type_0_item_data in self.contacts:
                contacts_type_0_item = contacts_type_0_item_data.to_dict()
                contacts.append(contacts_type_0_item)


        else:
            contacts = self.contacts

        customer_required_date: None | str | Unset
        if isinstance(self.customer_required_date, Unset):
            customer_required_date = UNSET
        elif isinstance(self.customer_required_date, datetime.date):
            customer_required_date = self.customer_required_date.isoformat()
        else:
            customer_required_date = self.customer_required_date

        events: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.events, Unset):
            events = []
            for events_item_data in self.events:
                events_item = events_item_data.to_dict()
                events.append(events_item)



        created_by: None | str | Unset
        if isinstance(self.created_by, Unset):
            created_by = UNSET
        else:
            created_by = self.created_by

        service: dict[str, Any] | None | Unset
        if isinstance(self.service, Unset):
            service = UNSET
        elif isinstance(self.service, DataService):
            service = self.service.to_dict()
        else:
            service = self.service


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if href is not UNSET:
            field_dict["href"] = href
        if type_ is not UNSET:
            field_dict["type"] = type_
        if status is not UNSET:
            field_dict["status"] = status
        if status_reason is not UNSET:
            field_dict["statusReason"] = status_reason
        if action_required is not UNSET:
            field_dict["actionRequired"] = action_required
        if preferred_appointment_date is not UNSET:
            field_dict["preferredAppointmentDate"] = preferred_appointment_date
        if network is not UNSET:
            field_dict["network"] = network
        if location_id is not UNSET:
            field_dict["locationId"] = location_id
        if order_reference is not UNSET:
            field_dict["orderReference"] = order_reference
        if sales_reference is not UNSET:
            field_dict["salesReference"] = sales_reference
        if bandwidth_product_sku is not UNSET:
            field_dict["bandwidthProductSku"] = bandwidth_product_sku
        if service_id is not UNSET:
            field_dict["serviceId"] = service_id
        if appointment_id is not UNSET:
            field_dict["appointmentId"] = appointment_id
        if tags is not UNSET:
            field_dict["tags"] = tags
        if ordered_at is not UNSET:
            field_dict["orderedAt"] = ordered_at
        if completed_at is not UNSET:
            field_dict["completedAt"] = completed_at
        if brand is not UNSET:
            field_dict["brand"] = brand
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if end_user_name is not UNSET:
            field_dict["endUserName"] = end_user_name
        if end_user_type is not UNSET:
            field_dict["endUserType"] = end_user_type
        if ntd_type is not UNSET:
            field_dict["ntdType"] = ntd_type
        if transfer_authority is not UNSET:
            field_dict["transferAuthority"] = transfer_authority
        if address is not UNSET:
            field_dict["address"] = address
        if poi is not UNSET:
            field_dict["poi"] = poi
        if plan is not UNSET:
            field_dict["plan"] = plan
        if restoration_sla_sku is not UNSET:
            field_dict["restorationSlaSku"] = restoration_sla_sku
        if addons is not UNSET:
            field_dict["addons"] = addons
        if static_ip is not UNSET:
            field_dict["staticIp"] = static_ip
        if ipv_4_type is not UNSET:
            field_dict["ipv4Type"] = ipv_4_type
        if routed_prefixes is not UNSET:
            field_dict["routedPrefixes"] = routed_prefixes
        if routed_prefix_justification is not UNSET:
            field_dict["routedPrefixJustification"] = routed_prefix_justification
        if ipv6 is not UNSET:
            field_dict["ipv6"] = ipv6
        if price is not UNSET:
            field_dict["price"] = price
        if contacts is not UNSET:
            field_dict["contacts"] = contacts
        if customer_required_date is not UNSET:
            field_dict["customerRequiredDate"] = customer_required_date
        if events is not UNSET:
            field_dict["events"] = events
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if service is not UNSET:
            field_dict["service"] = service

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_order_action_required_type_0 import DataOrderActionRequiredType0 # noqa: PLC0415
        from ..models.data_order_addons_item import DataOrderAddonsItem # noqa: PLC0415
        from ..models.data_order_contacts_type_0_item import DataOrderContactsType0Item # noqa: PLC0415
        from ..models.data_order_events_item import DataOrderEventsItem # noqa: PLC0415
        from ..models.data_order_plan_type_0 import DataOrderPlanType0 # noqa: PLC0415
        from ..models.data_order_price_type_0 import DataOrderPriceType0 # noqa: PLC0415
        from ..models.data_service import DataService # noqa: PLC0415
        from ..models.transfer_authority import TransferAuthority # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        href = d.pop("href", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: DataOrderType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_data_order_type(_type_)




        _status = d.pop("status", UNSET)
        status: DataOrderStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_data_order_status(_status)




        def _parse_status_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status_reason = _parse_status_reason(d.pop("statusReason", UNSET))


        def _parse_action_required(data: object) -> DataOrderActionRequiredType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                action_required_type_0 = DataOrderActionRequiredType0.from_dict(data)



                return action_required_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataOrderActionRequiredType0 | None | Unset, data)

        action_required = _parse_action_required(d.pop("actionRequired", UNSET))


        def _parse_preferred_appointment_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                preferred_appointment_date_type_0 = datetime.date.fromisoformat(data)



                return preferred_appointment_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        preferred_appointment_date = _parse_preferred_appointment_date(d.pop("preferredAppointmentDate", UNSET))


        _network = d.pop("network", UNSET)
        network: DataOrderNetwork | Unset
        if isinstance(_network,  Unset):
            network = UNSET
        else:
            network = check_data_order_network(_network)




        location_id = d.pop("locationId", UNSET)

        def _parse_order_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_reference = _parse_order_reference(d.pop("orderReference", UNSET))


        def _parse_sales_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sales_reference = _parse_sales_reference(d.pop("salesReference", UNSET))


        def _parse_bandwidth_product_sku(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bandwidth_product_sku = _parse_bandwidth_product_sku(d.pop("bandwidthProductSku", UNSET))


        def _parse_service_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_id = _parse_service_id(d.pop("serviceId", UNSET))


        def _parse_appointment_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        appointment_id = _parse_appointment_id(d.pop("appointmentId", UNSET))


        tags = cast(list[str], d.pop("tags", UNSET))


        _ordered_at = d.pop("orderedAt", UNSET)
        ordered_at: datetime.datetime | Unset
        if isinstance(_ordered_at,  Unset):
            ordered_at = UNSET
        else:
            ordered_at = datetime.datetime.fromisoformat(_ordered_at)




        def _parse_completed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)



                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        completed_at = _parse_completed_at(d.pop("completedAt", UNSET))


        def _parse_brand(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_brand_id_type_0 = UUID(data)



                return componentsschemas_brand_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        brand = _parse_brand(d.pop("brand", UNSET))


        def _parse_end_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user = _parse_end_user(d.pop("endUser", UNSET))


        def _parse_end_user_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user_name = _parse_end_user_name(d.pop("endUserName", UNSET))


        def _parse_end_user_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user_type = _parse_end_user_type(d.pop("endUserType", UNSET))


        def _parse_ntd_type(data: object) -> DataOrderNtdTypeType1 | DataOrderNtdTypeType2Type1 | DataOrderNtdTypeType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ntd_type_type_1 = check_data_order_ntd_type_type_1(data)



                return ntd_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ntd_type_type_2_type_1 = check_data_order_ntd_type_type_2_type_1(data)



                return ntd_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ntd_type_type_3_type_1 = check_data_order_ntd_type_type_3_type_1(data)



                return ntd_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataOrderNtdTypeType1 | DataOrderNtdTypeType2Type1 | DataOrderNtdTypeType3Type1 | None | Unset, data)

        ntd_type = _parse_ntd_type(d.pop("ntdType", UNSET))


        def _parse_transfer_authority(data: object) -> None | TransferAuthority | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                transfer_authority_type_0 = TransferAuthority.from_dict(data)



                return transfer_authority_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TransferAuthority | Unset, data)

        transfer_authority = _parse_transfer_authority(d.pop("transferAuthority", UNSET))


        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))


        def _parse_poi(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        poi = _parse_poi(d.pop("poi", UNSET))


        def _parse_plan(data: object) -> DataOrderPlanType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                plan_type_0 = DataOrderPlanType0.from_dict(data)



                return plan_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataOrderPlanType0 | None | Unset, data)

        plan = _parse_plan(d.pop("plan", UNSET))


        def _parse_restoration_sla_sku(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        restoration_sla_sku = _parse_restoration_sla_sku(d.pop("restorationSlaSku", UNSET))


        _addons = d.pop("addons", UNSET)
        addons: list[DataOrderAddonsItem] | Unset = UNSET
        if _addons is not UNSET:
            addons = []
            for addons_item_data in _addons:
                addons_item = DataOrderAddonsItem.from_dict(addons_item_data)



                addons.append(addons_item)


        static_ip = d.pop("staticIp", UNSET)

        _ipv_4_type = d.pop("ipv4Type", UNSET)
        ipv_4_type: DataOrderIpv4Type | Unset
        if isinstance(_ipv_4_type,  Unset):
            ipv_4_type = UNSET
        else:
            ipv_4_type = check_data_order_ipv_4_type(_ipv_4_type)




        _routed_prefixes = d.pop("routedPrefixes", UNSET)
        routed_prefixes: list[DataOrderRoutedPrefixesItem] | Unset = UNSET
        if _routed_prefixes is not UNSET:
            routed_prefixes = []
            for routed_prefixes_item_data in _routed_prefixes:
                routed_prefixes_item = check_data_order_routed_prefixes_item(routed_prefixes_item_data)



                routed_prefixes.append(routed_prefixes_item)


        def _parse_routed_prefix_justification(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        routed_prefix_justification = _parse_routed_prefix_justification(d.pop("routedPrefixJustification", UNSET))


        def _parse_ipv6(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        ipv6 = _parse_ipv6(d.pop("ipv6", UNSET))


        def _parse_price(data: object) -> DataOrderPriceType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                price_type_0 = DataOrderPriceType0.from_dict(data)



                return price_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataOrderPriceType0 | None | Unset, data)

        price = _parse_price(d.pop("price", UNSET))


        def _parse_contacts(data: object) -> list[DataOrderContactsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                contacts_type_0 = []
                _contacts_type_0 = data
                for contacts_type_0_item_data in (_contacts_type_0):
                    contacts_type_0_item = DataOrderContactsType0Item.from_dict(contacts_type_0_item_data)



                    contacts_type_0.append(contacts_type_0_item)

                return contacts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DataOrderContactsType0Item] | None | Unset, data)

        contacts = _parse_contacts(d.pop("contacts", UNSET))


        def _parse_customer_required_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                customer_required_date_type_0 = datetime.date.fromisoformat(data)



                return customer_required_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        customer_required_date = _parse_customer_required_date(d.pop("customerRequiredDate", UNSET))


        _events = d.pop("events", UNSET)
        events: list[DataOrderEventsItem] | Unset = UNSET
        if _events is not UNSET:
            events = []
            for events_item_data in _events:
                events_item = DataOrderEventsItem.from_dict(events_item_data)



                events.append(events_item)


        def _parse_created_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_by = _parse_created_by(d.pop("createdBy", UNSET))


        def _parse_service(data: object) -> DataService | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                service_type_0 = DataService.from_dict(data)



                return service_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataService | None | Unset, data)

        service = _parse_service(d.pop("service", UNSET))


        data_order = cls(
            id=id,
            href=href,
            type_=type_,
            status=status,
            status_reason=status_reason,
            action_required=action_required,
            preferred_appointment_date=preferred_appointment_date,
            network=network,
            location_id=location_id,
            order_reference=order_reference,
            sales_reference=sales_reference,
            bandwidth_product_sku=bandwidth_product_sku,
            service_id=service_id,
            appointment_id=appointment_id,
            tags=tags,
            ordered_at=ordered_at,
            completed_at=completed_at,
            brand=brand,
            end_user=end_user,
            end_user_name=end_user_name,
            end_user_type=end_user_type,
            ntd_type=ntd_type,
            transfer_authority=transfer_authority,
            address=address,
            poi=poi,
            plan=plan,
            restoration_sla_sku=restoration_sla_sku,
            addons=addons,
            static_ip=static_ip,
            ipv_4_type=ipv_4_type,
            routed_prefixes=routed_prefixes,
            routed_prefix_justification=routed_prefix_justification,
            ipv6=ipv6,
            price=price,
            contacts=contacts,
            customer_required_date=customer_required_date,
            events=events,
            created_by=created_by,
            service=service,
        )


        data_order.additional_properties = d
        return data_order

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
