from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.enterprise_ethernet_order_bandwidth import check_enterprise_ethernet_order_bandwidth
from ..models.enterprise_ethernet_order_bandwidth import EnterpriseEthernetOrderBandwidth
from ..models.enterprise_ethernet_order_class_of_service import check_enterprise_ethernet_order_class_of_service
from ..models.enterprise_ethernet_order_class_of_service import EnterpriseEthernetOrderClassOfService
from ..models.enterprise_ethernet_order_enterprise_ethernet_step import check_enterprise_ethernet_order_enterprise_ethernet_step
from ..models.enterprise_ethernet_order_enterprise_ethernet_step import EnterpriseEthernetOrderEnterpriseEthernetStep
from ..models.enterprise_ethernet_order_interface_type import check_enterprise_ethernet_order_interface_type
from ..models.enterprise_ethernet_order_interface_type import EnterpriseEthernetOrderInterfaceType
from ..models.enterprise_ethernet_order_mounting import check_enterprise_ethernet_order_mounting
from ..models.enterprise_ethernet_order_mounting import EnterpriseEthernetOrderMounting
from ..models.enterprise_ethernet_order_power_supply_1 import check_enterprise_ethernet_order_power_supply_1
from ..models.enterprise_ethernet_order_power_supply_1 import EnterpriseEthernetOrderPowerSupply1
from ..models.enterprise_ethernet_order_power_supply_2_type_1 import check_enterprise_ethernet_order_power_supply_2_type_1
from ..models.enterprise_ethernet_order_power_supply_2_type_1 import EnterpriseEthernetOrderPowerSupply2Type1
from ..models.enterprise_ethernet_order_power_supply_2_type_2_type_1 import check_enterprise_ethernet_order_power_supply_2_type_2_type_1
from ..models.enterprise_ethernet_order_power_supply_2_type_2_type_1 import EnterpriseEthernetOrderPowerSupply2Type2Type1
from ..models.enterprise_ethernet_order_power_supply_2_type_3_type_1 import check_enterprise_ethernet_order_power_supply_2_type_3_type_1
from ..models.enterprise_ethernet_order_power_supply_2_type_3_type_1 import EnterpriseEthernetOrderPowerSupply2Type3Type1
from ..models.enterprise_ethernet_order_restoration_sla import check_enterprise_ethernet_order_restoration_sla
from ..models.enterprise_ethernet_order_restoration_sla import EnterpriseEthernetOrderRestorationSla
from ..models.enterprise_ethernet_order_state import check_enterprise_ethernet_order_state
from ..models.enterprise_ethernet_order_state import EnterpriseEthernetOrderState
from ..models.enterprise_ethernet_order_status import check_enterprise_ethernet_order_status
from ..models.enterprise_ethernet_order_status import EnterpriseEthernetOrderStatus
from ..models.enterprise_ethernet_order_term import check_enterprise_ethernet_order_term
from ..models.enterprise_ethernet_order_term import EnterpriseEthernetOrderTerm
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.enterprise_ethernet_btd_mounting_change import EnterpriseEthernetBtdMountingChange
  from ..models.enterprise_ethernet_build_cost_approval import EnterpriseEthernetBuildCostApproval
  from ..models.enterprise_ethernet_order_carrier import EnterpriseEthernetOrderCarrier
  from ..models.enterprise_ethernet_order_price_type_0 import EnterpriseEthernetOrderPriceType0
  from ..models.enterprise_ethernet_order_site_access import EnterpriseEthernetOrderSiteAccess
  from ..models.enterprise_ethernet_order_site_contact import EnterpriseEthernetOrderSiteContact
  from ..models.metadata import Metadata





T = TypeVar("T", bound="EnterpriseEthernetOrder")



@_attrs_define
class EnterpriseEthernetOrder:
    """ An NBN Enterprise Ethernet order, placed on one of your in-date quotes. Our staff accept it and place it with the
    carrier; from then on `carrier` holds what the carrier tells us, read every fifteen minutes. When the carrier
    completes it, the service is made for `endUser` and billing starts on the product it was priced on, for `term`
    months.

        Attributes:
            id (UUID): The order's id, as `orderId` on `order.statusChanged`.
            status (EnterpriseEthernetOrderStatus): The published status, in the words `order.statusChanged` uses.
            state (EnterpriseEthernetOrderState): Where the order is: `submitted` (waiting for our staff), `accepted`,
                `placed` (with the carrier), `complete`, `rejected` or `cancelled`.
            enterprise_ethernet_step (EnterpriseEthernetOrderEnterpriseEthernetStep): The latest step, ours or the
                carrier's.
            status_reason (None | str): Why it was rejected or cancelled. Null otherwise.
            quote_id (str):  Example: EEQ-0003442570.
            location_id (str):  Example: LOC000123456789.
            address (None | str):
            end_user (None | str): The business end user the service is for, by number. Example: 100042.
            class_of_service (EnterpriseEthernetOrderClassOfService):
            bandwidth (EnterpriseEthernetOrderBandwidth): In Mbps.
            term (EnterpriseEthernetOrderTerm): The contract term, in months.
            product_sku (None | str): The catalogue product the order was priced on, and bills on. Example:
                NBN_EE_LOW_R1_R3_500_36M_CBD.
            price (EnterpriseEthernetOrderPriceType0 | None): The monthly price the order was placed at, ex GST.
            restoration_sla (EnterpriseEthernetOrderRestorationSla):
            mounting (EnterpriseEthernetOrderMounting): How the BTD is to be mounted. A BTD mounting change, once done, sets
                it.
            btd_device_version (None | str): The BTD device version the order is to be fitted with. Null until a BTD
                mounting change sets it: the order itself does not ask for one. Example: BTD-2.1.
            btd_mounting_change (EnterpriseEthernetBtdMountingChange | None): The latest BTD mounting change asked for with
                `PATCH /nbn/orders/update_btd_mounting`, and where it stands. Null when none has been asked for.
            build_cost_approval (EnterpriseEthernetBuildCostApproval | None): The latest higher build cost NBN asked for
                after assessing the premises, and where it stands. While it is `Pending` the order is on hold for your answer.
                Null when there has been none.
            power_supply_1 (EnterpriseEthernetOrderPowerSupply1):
            power_supply_2 (EnterpriseEthernetOrderPowerSupply2Type1 | EnterpriseEthernetOrderPowerSupply2Type2Type1 |
                EnterpriseEthernetOrderPowerSupply2Type3Type1 | None): Null when no second supply is needed.
            interface_type (EnterpriseEthernetOrderInterfaceType):
            site_contact (EnterpriseEthernetOrderSiteContact):
            site_access (EnterpriseEthernetOrderSiteAccess):
            order_reference (None | str): Your own reference for the order.
            notes (None | str):
            external_ref (None | str): Your own reference for this object, such as your customer or job id. It saves you
                keeping a map from our ids to yours. It can be up to 64 letters, digits, `_`, `.` or `-`. It is unique on your
                account for each kind of object. Two trunks cannot share one, but a trunk and a ticket can, and so can a trunk
                and a VPN user. Trunks, residential lines, Teams Direct Routing services and Voice API applications count as one
                kind, so a trunk and a line cannot share one either. A port in takes one too, kept for the port. The list's
                `externalRef` filter matches it exactly. Set it on create or with PATCH, on create only for a port in, or on an
                SMS sender request when you ask for the sender. Send null to clear it. Null when none is set. Example:
                CUST-1042.
            metadata (Metadata): Your own key-value pairs on this object. You can set at most 20 keys. Each key can be up to
                40 letters, digits, `_`, `.` or `-`. Each value is text of up to 255 characters. We store them and send them
                back on reads and webhooks. We never act on them. A map you send replaces the one we hold. Send `{}` or null to
                clear it. An empty object when none is set. Example: {'costCentre': 'BNE-04', 'salesRep': 'jlee'}.
            carrier (EnterpriseEthernetOrderCarrier): What the carrier tells us about the order once we have placed it.
            service_id (None | str): The service the order made, once the carrier has completed it.
            ordered_at (datetime.datetime | None):
            completed_at (datetime.datetime | None):
            updated_at (datetime.datetime | None):
            brand (None | Unset | UUID): The brand it belongs to, by its id from `GET /brands`. Null when it belongs to no
                brand. Example: 0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10.
            end_user_name (None | str | Unset):
     """

    id: UUID
    status: EnterpriseEthernetOrderStatus
    state: EnterpriseEthernetOrderState
    enterprise_ethernet_step: EnterpriseEthernetOrderEnterpriseEthernetStep
    status_reason: None | str
    quote_id: str
    location_id: str
    address: None | str
    end_user: None | str
    class_of_service: EnterpriseEthernetOrderClassOfService
    bandwidth: EnterpriseEthernetOrderBandwidth
    term: EnterpriseEthernetOrderTerm
    product_sku: None | str
    price: EnterpriseEthernetOrderPriceType0 | None
    restoration_sla: EnterpriseEthernetOrderRestorationSla
    mounting: EnterpriseEthernetOrderMounting
    btd_device_version: None | str
    btd_mounting_change: EnterpriseEthernetBtdMountingChange | None
    build_cost_approval: EnterpriseEthernetBuildCostApproval | None
    power_supply_1: EnterpriseEthernetOrderPowerSupply1
    power_supply_2: EnterpriseEthernetOrderPowerSupply2Type1 | EnterpriseEthernetOrderPowerSupply2Type2Type1 | EnterpriseEthernetOrderPowerSupply2Type3Type1 | None
    interface_type: EnterpriseEthernetOrderInterfaceType
    site_contact: EnterpriseEthernetOrderSiteContact
    site_access: EnterpriseEthernetOrderSiteAccess
    order_reference: None | str
    notes: None | str
    external_ref: None | str
    metadata: Metadata
    carrier: EnterpriseEthernetOrderCarrier
    service_id: None | str
    ordered_at: datetime.datetime | None
    completed_at: datetime.datetime | None
    updated_at: datetime.datetime | None
    brand: None | Unset | UUID = UNSET
    end_user_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.enterprise_ethernet_btd_mounting_change import EnterpriseEthernetBtdMountingChange # noqa: PLC0415
        from ..models.enterprise_ethernet_build_cost_approval import EnterpriseEthernetBuildCostApproval # noqa: PLC0415
        from ..models.enterprise_ethernet_order_carrier import EnterpriseEthernetOrderCarrier # noqa: PLC0415
        from ..models.enterprise_ethernet_order_price_type_0 import EnterpriseEthernetOrderPriceType0 # noqa: PLC0415
        from ..models.enterprise_ethernet_order_site_access import EnterpriseEthernetOrderSiteAccess # noqa: PLC0415
        from ..models.enterprise_ethernet_order_site_contact import EnterpriseEthernetOrderSiteContact # noqa: PLC0415
        from ..models.metadata import Metadata # noqa: PLC0415
        id = str(self.id)

        status: str = self.status

        state: str = self.state

        enterprise_ethernet_step: str = self.enterprise_ethernet_step

        status_reason: None | str
        status_reason = self.status_reason

        quote_id = self.quote_id

        location_id = self.location_id

        address: None | str
        address = self.address

        end_user: None | str
        end_user = self.end_user

        class_of_service: str = self.class_of_service

        bandwidth: int = self.bandwidth

        term: int = self.term

        product_sku: None | str
        product_sku = self.product_sku

        price: dict[str, Any] | None
        if isinstance(self.price, EnterpriseEthernetOrderPriceType0):
            price = self.price.to_dict()
        else:
            price = self.price

        restoration_sla: str = self.restoration_sla

        mounting: str = self.mounting

        btd_device_version: None | str
        btd_device_version = self.btd_device_version

        btd_mounting_change: dict[str, Any] | None
        if isinstance(self.btd_mounting_change, EnterpriseEthernetBtdMountingChange):
            btd_mounting_change = self.btd_mounting_change.to_dict()
        else:
            btd_mounting_change = self.btd_mounting_change

        build_cost_approval: dict[str, Any] | None
        if isinstance(self.build_cost_approval, EnterpriseEthernetBuildCostApproval):
            build_cost_approval = self.build_cost_approval.to_dict()
        else:
            build_cost_approval = self.build_cost_approval

        power_supply_1: str = self.power_supply_1

        power_supply_2: None | str
        if isinstance(self.power_supply_2, str):
            power_supply_2 = self.power_supply_2
        elif isinstance(self.power_supply_2, str):
            power_supply_2 = self.power_supply_2
        elif isinstance(self.power_supply_2, str):
            power_supply_2 = self.power_supply_2
        else:
            power_supply_2 = self.power_supply_2

        interface_type: str = self.interface_type

        site_contact = self.site_contact.to_dict()

        site_access = self.site_access.to_dict()

        order_reference: None | str
        order_reference = self.order_reference

        notes: None | str
        notes = self.notes

        external_ref: None | str
        external_ref = self.external_ref

        metadata = self.metadata.to_dict()

        carrier = self.carrier.to_dict()

        service_id: None | str
        service_id = self.service_id

        ordered_at: None | str
        if isinstance(self.ordered_at, datetime.datetime):
            ordered_at = self.ordered_at.isoformat()
        else:
            ordered_at = self.ordered_at

        completed_at: None | str
        if isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        brand: None | str | Unset
        if isinstance(self.brand, Unset):
            brand = UNSET
        elif isinstance(self.brand, UUID):
            brand = str(self.brand)
        else:
            brand = self.brand

        end_user_name: None | str | Unset
        if isinstance(self.end_user_name, Unset):
            end_user_name = UNSET
        else:
            end_user_name = self.end_user_name


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "status": status,
            "state": state,
            "enterpriseEthernetStep": enterprise_ethernet_step,
            "statusReason": status_reason,
            "quoteId": quote_id,
            "locationId": location_id,
            "address": address,
            "endUser": end_user,
            "classOfService": class_of_service,
            "bandwidth": bandwidth,
            "term": term,
            "productSku": product_sku,
            "price": price,
            "restorationSla": restoration_sla,
            "mounting": mounting,
            "btdDeviceVersion": btd_device_version,
            "btdMountingChange": btd_mounting_change,
            "buildCostApproval": build_cost_approval,
            "powerSupply1": power_supply_1,
            "powerSupply2": power_supply_2,
            "interfaceType": interface_type,
            "siteContact": site_contact,
            "siteAccess": site_access,
            "orderReference": order_reference,
            "notes": notes,
            "externalRef": external_ref,
            "metadata": metadata,
            "carrier": carrier,
            "serviceId": service_id,
            "orderedAt": ordered_at,
            "completedAt": completed_at,
            "updatedAt": updated_at,
        })
        if brand is not UNSET:
            field_dict["brand"] = brand
        if end_user_name is not UNSET:
            field_dict["endUserName"] = end_user_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.enterprise_ethernet_btd_mounting_change import EnterpriseEthernetBtdMountingChange # noqa: PLC0415
        from ..models.enterprise_ethernet_build_cost_approval import EnterpriseEthernetBuildCostApproval # noqa: PLC0415
        from ..models.enterprise_ethernet_order_carrier import EnterpriseEthernetOrderCarrier # noqa: PLC0415
        from ..models.enterprise_ethernet_order_price_type_0 import EnterpriseEthernetOrderPriceType0 # noqa: PLC0415
        from ..models.enterprise_ethernet_order_site_access import EnterpriseEthernetOrderSiteAccess # noqa: PLC0415
        from ..models.enterprise_ethernet_order_site_contact import EnterpriseEthernetOrderSiteContact # noqa: PLC0415
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        status = check_enterprise_ethernet_order_status(d.pop("status"))




        state = check_enterprise_ethernet_order_state(d.pop("state"))




        enterprise_ethernet_step = check_enterprise_ethernet_order_enterprise_ethernet_step(d.pop("enterpriseEthernetStep"))




        def _parse_status_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status_reason = _parse_status_reason(d.pop("statusReason"))


        quote_id = d.pop("quoteId")

        location_id = d.pop("locationId")

        def _parse_address(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        address = _parse_address(d.pop("address"))


        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        class_of_service = check_enterprise_ethernet_order_class_of_service(d.pop("classOfService"))




        bandwidth = check_enterprise_ethernet_order_bandwidth(d.pop("bandwidth"))




        term = check_enterprise_ethernet_order_term(d.pop("term"))




        def _parse_product_sku(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        product_sku = _parse_product_sku(d.pop("productSku"))


        def _parse_price(data: object) -> EnterpriseEthernetOrderPriceType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                price_type_0 = EnterpriseEthernetOrderPriceType0.from_dict(data)



                return price_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EnterpriseEthernetOrderPriceType0 | None, data)

        price = _parse_price(d.pop("price"))


        restoration_sla = check_enterprise_ethernet_order_restoration_sla(d.pop("restorationSla"))




        mounting = check_enterprise_ethernet_order_mounting(d.pop("mounting"))




        def _parse_btd_device_version(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        btd_device_version = _parse_btd_device_version(d.pop("btdDeviceVersion"))


        def _parse_btd_mounting_change(data: object) -> EnterpriseEthernetBtdMountingChange | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                btd_mounting_change_type_0 = EnterpriseEthernetBtdMountingChange.from_dict(data)



                return btd_mounting_change_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EnterpriseEthernetBtdMountingChange | None, data)

        btd_mounting_change = _parse_btd_mounting_change(d.pop("btdMountingChange"))


        def _parse_build_cost_approval(data: object) -> EnterpriseEthernetBuildCostApproval | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                build_cost_approval_type_0 = EnterpriseEthernetBuildCostApproval.from_dict(data)



                return build_cost_approval_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EnterpriseEthernetBuildCostApproval | None, data)

        build_cost_approval = _parse_build_cost_approval(d.pop("buildCostApproval"))


        power_supply_1 = check_enterprise_ethernet_order_power_supply_1(d.pop("powerSupply1"))




        def _parse_power_supply_2(data: object) -> EnterpriseEthernetOrderPowerSupply2Type1 | EnterpriseEthernetOrderPowerSupply2Type2Type1 | EnterpriseEthernetOrderPowerSupply2Type3Type1 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                power_supply_2_type_1 = check_enterprise_ethernet_order_power_supply_2_type_1(data)



                return power_supply_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                power_supply_2_type_2_type_1 = check_enterprise_ethernet_order_power_supply_2_type_2_type_1(data)



                return power_supply_2_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                power_supply_2_type_3_type_1 = check_enterprise_ethernet_order_power_supply_2_type_3_type_1(data)



                return power_supply_2_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EnterpriseEthernetOrderPowerSupply2Type1 | EnterpriseEthernetOrderPowerSupply2Type2Type1 | EnterpriseEthernetOrderPowerSupply2Type3Type1 | None, data)

        power_supply_2 = _parse_power_supply_2(d.pop("powerSupply2"))


        interface_type = check_enterprise_ethernet_order_interface_type(d.pop("interfaceType"))




        site_contact = EnterpriseEthernetOrderSiteContact.from_dict(d.pop("siteContact"))




        site_access = EnterpriseEthernetOrderSiteAccess.from_dict(d.pop("siteAccess"))




        def _parse_order_reference(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        order_reference = _parse_order_reference(d.pop("orderReference"))


        def _parse_notes(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        notes = _parse_notes(d.pop("notes"))


        def _parse_external_ref(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_ref = _parse_external_ref(d.pop("externalRef"))


        metadata = Metadata.from_dict(d.pop("metadata"))




        carrier = EnterpriseEthernetOrderCarrier.from_dict(d.pop("carrier"))




        def _parse_service_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        service_id = _parse_service_id(d.pop("serviceId"))


        def _parse_ordered_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ordered_at_type_0 = datetime.datetime.fromisoformat(data)



                return ordered_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        ordered_at = _parse_ordered_at(d.pop("orderedAt"))


        def _parse_completed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)



                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        completed_at = _parse_completed_at(d.pop("completedAt"))


        def _parse_updated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        updated_at = _parse_updated_at(d.pop("updatedAt"))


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


        def _parse_end_user_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user_name = _parse_end_user_name(d.pop("endUserName", UNSET))


        enterprise_ethernet_order = cls(
            id=id,
            status=status,
            state=state,
            enterprise_ethernet_step=enterprise_ethernet_step,
            status_reason=status_reason,
            quote_id=quote_id,
            location_id=location_id,
            address=address,
            end_user=end_user,
            class_of_service=class_of_service,
            bandwidth=bandwidth,
            term=term,
            product_sku=product_sku,
            price=price,
            restoration_sla=restoration_sla,
            mounting=mounting,
            btd_device_version=btd_device_version,
            btd_mounting_change=btd_mounting_change,
            build_cost_approval=build_cost_approval,
            power_supply_1=power_supply_1,
            power_supply_2=power_supply_2,
            interface_type=interface_type,
            site_contact=site_contact,
            site_access=site_access,
            order_reference=order_reference,
            notes=notes,
            external_ref=external_ref,
            metadata=metadata,
            carrier=carrier,
            service_id=service_id,
            ordered_at=ordered_at,
            completed_at=completed_at,
            updated_at=updated_at,
            brand=brand,
            end_user_name=end_user_name,
        )


        enterprise_ethernet_order.additional_properties = d
        return enterprise_ethernet_order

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
