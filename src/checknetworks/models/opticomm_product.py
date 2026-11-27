from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.opticomm_product_end_user_type import check_opticomm_product_end_user_type
from ..models.opticomm_product_end_user_type import OpticommProductEndUserType
from ..models.opticomm_product_priority_assist import check_opticomm_product_priority_assist
from ..models.opticomm_product_priority_assist import OpticommProductPriorityAssist
from ..models.opticomm_product_status import check_opticomm_product_status
from ..models.opticomm_product_status import OpticommProductStatus
from ..models.opticomm_product_suspension_takes_effect import check_opticomm_product_suspension_takes_effect
from ..models.opticomm_product_suspension_takes_effect import OpticommProductSuspensionTakesEffect
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.opticomm_product_place_item import OpticommProductPlaceItem
  from ..models.opticomm_product_product_characteristic_item import OpticommProductProductCharacteristicItem
  from ..models.opticomm_product_product_specification import OpticommProductProductSpecification
  from ..models.opticomm_product_realizing_resource_item import OpticommProductRealizingResourceItem
  from ..models.opticomm_product_record import OpticommProductRecord





T = TypeVar("T", bound="OpticommProduct")



@_attrs_define
class OpticommProduct:
    """ An Opticomm service. It is the carrier's own npis-product-inventory `Product` document, relayed as Opticomm produces
    it. It differs from the carrier's response in three ways. We remove our account and interconnect identifiers.
    Hyperlinks point at this API. A service we hold suspended carries `suspensionTakesEffect`. `name` carries your
    reference, not the name we use with the carrier.

        Attributes:
            id (str | Unset): The Product Instance (OPI #). It is the product key across this API. Example: OPI000000000000.
            href (str | Unset): Link to this product on this API.
            type_ (str | Unset): The product class. For an end-user service, it is the access technology. Example: FTTP.
            base_type (str | Unset):  Example: OpticommProduct.
            referred_type (str | Unset):
            description (str | Unset):  Example: Opticomm FTTP Service.
            status (OpticommProductStatus | Unset): The product lifecycle status, as the carrier holds it.
            suspension_takes_effect (OpticommProductSuspensionTakesEffect | Unset): Our own field. It is present only while
                we hold the service suspended, and says how soon the suspension takes effect. It is `within 1 business day` for
                an Opticomm L3 service, which Opticomm suspends for us. It is `within 15 minutes` for a service we cut
                ourselves. Absent otherwise. Example: within 1 business day.
            name (str | Unset): Your reference for the service. Example: PO-2026-04821.
            access_service_technology_type (str | Unset):  Example: FTTP.
            is_bundle (str | Unset):
            is_customer_visible (str | Unset):
            order_date (str | Unset): When the product was ordered.
            start_date (str | Unset): When the product started.
            termination_date (str | Unset): When the product terminated.
            product_serial_number (str | Unset):
            product_term (str | Unset):
            priority_assist (OpticommProductPriorityAssist | Unset):
            order_sla (str | Unset):
            end_user_type (OpticommProductEndUserType | Unset):
            oac_type (str | Unset):
            oac_transient_id (str | Unset):
            bandwidth_profile (str | Unset):  Example: Opt-WSL3-500-50.
            connected_to_oui (str | Unset):
            oui_type (str | Unset):
            vlan_mode (str | Unset):
            speed_and_duplex (str | Unset):
            oui_transient_id (str | Unset):
            osa_id (str | Unset):
            ovc_type (str | Unset):
            tc_1_bandwidth_profile (str | Unset):
            tc_2_bandwidth_profile (str | Unset):
            tc_4_bandwidth_profile (str | Unset):
            tc_4_inclusions (str | Unset):
            interface_rate (str | Unset):
            interface_type (str | Unset):
            port_id (Any | Unset): The NTD port number.
            vlan (str | Unset):
            product_specification (OpticommProductProductSpecification | Unset):
            product_ref (list[OpticommProductRecord] | Unset): The realised records under this product. They are the access
                service (OAC), the NTD (OTD) and, nested within it, the NTD ports (OUI).
            place (list[OpticommProductPlaceItem] | Unset): The property the service is delivered at.
            product_characteristic (list[OpticommProductProductCharacteristicItem] | Unset):
            realizing_resource (list[OpticommProductRealizingResourceItem] | Unset):
     """

    id: str | Unset = UNSET
    href: str | Unset = UNSET
    type_: str | Unset = UNSET
    base_type: str | Unset = UNSET
    referred_type: str | Unset = UNSET
    description: str | Unset = UNSET
    status: OpticommProductStatus | Unset = UNSET
    suspension_takes_effect: OpticommProductSuspensionTakesEffect | Unset = UNSET
    name: str | Unset = UNSET
    access_service_technology_type: str | Unset = UNSET
    is_bundle: str | Unset = UNSET
    is_customer_visible: str | Unset = UNSET
    order_date: str | Unset = UNSET
    start_date: str | Unset = UNSET
    termination_date: str | Unset = UNSET
    product_serial_number: str | Unset = UNSET
    product_term: str | Unset = UNSET
    priority_assist: OpticommProductPriorityAssist | Unset = UNSET
    order_sla: str | Unset = UNSET
    end_user_type: OpticommProductEndUserType | Unset = UNSET
    oac_type: str | Unset = UNSET
    oac_transient_id: str | Unset = UNSET
    bandwidth_profile: str | Unset = UNSET
    connected_to_oui: str | Unset = UNSET
    oui_type: str | Unset = UNSET
    vlan_mode: str | Unset = UNSET
    speed_and_duplex: str | Unset = UNSET
    oui_transient_id: str | Unset = UNSET
    osa_id: str | Unset = UNSET
    ovc_type: str | Unset = UNSET
    tc_1_bandwidth_profile: str | Unset = UNSET
    tc_2_bandwidth_profile: str | Unset = UNSET
    tc_4_bandwidth_profile: str | Unset = UNSET
    tc_4_inclusions: str | Unset = UNSET
    interface_rate: str | Unset = UNSET
    interface_type: str | Unset = UNSET
    port_id: Any | Unset = UNSET
    vlan: str | Unset = UNSET
    product_specification: OpticommProductProductSpecification | Unset = UNSET
    product_ref: list[OpticommProductRecord] | Unset = UNSET
    place: list[OpticommProductPlaceItem] | Unset = UNSET
    product_characteristic: list[OpticommProductProductCharacteristicItem] | Unset = UNSET
    realizing_resource: list[OpticommProductRealizingResourceItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.opticomm_product_place_item import OpticommProductPlaceItem # noqa: PLC0415
        from ..models.opticomm_product_product_characteristic_item import OpticommProductProductCharacteristicItem # noqa: PLC0415
        from ..models.opticomm_product_product_specification import OpticommProductProductSpecification # noqa: PLC0415
        from ..models.opticomm_product_realizing_resource_item import OpticommProductRealizingResourceItem # noqa: PLC0415
        from ..models.opticomm_product_record import OpticommProductRecord # noqa: PLC0415
        id = self.id

        href = self.href

        type_ = self.type_

        base_type = self.base_type

        referred_type = self.referred_type

        description = self.description

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        suspension_takes_effect: str | Unset = UNSET
        if not isinstance(self.suspension_takes_effect, Unset):
            suspension_takes_effect = self.suspension_takes_effect


        name = self.name

        access_service_technology_type = self.access_service_technology_type

        is_bundle = self.is_bundle

        is_customer_visible = self.is_customer_visible

        order_date = self.order_date

        start_date = self.start_date

        termination_date = self.termination_date

        product_serial_number = self.product_serial_number

        product_term = self.product_term

        priority_assist: str | Unset = UNSET
        if not isinstance(self.priority_assist, Unset):
            priority_assist = self.priority_assist


        order_sla = self.order_sla

        end_user_type: str | Unset = UNSET
        if not isinstance(self.end_user_type, Unset):
            end_user_type = self.end_user_type


        oac_type = self.oac_type

        oac_transient_id = self.oac_transient_id

        bandwidth_profile = self.bandwidth_profile

        connected_to_oui = self.connected_to_oui

        oui_type = self.oui_type

        vlan_mode = self.vlan_mode

        speed_and_duplex = self.speed_and_duplex

        oui_transient_id = self.oui_transient_id

        osa_id = self.osa_id

        ovc_type = self.ovc_type

        tc_1_bandwidth_profile = self.tc_1_bandwidth_profile

        tc_2_bandwidth_profile = self.tc_2_bandwidth_profile

        tc_4_bandwidth_profile = self.tc_4_bandwidth_profile

        tc_4_inclusions = self.tc_4_inclusions

        interface_rate = self.interface_rate

        interface_type = self.interface_type

        port_id = self.port_id

        vlan = self.vlan

        product_specification: dict[str, Any] | Unset = UNSET
        if not isinstance(self.product_specification, Unset):
            product_specification = self.product_specification.to_dict()

        product_ref: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.product_ref, Unset):
            product_ref = []
            for product_ref_item_data in self.product_ref:
                product_ref_item = product_ref_item_data.to_dict()
                product_ref.append(product_ref_item)



        place: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.place, Unset):
            place = []
            for place_item_data in self.place:
                place_item = place_item_data.to_dict()
                place.append(place_item)



        product_characteristic: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.product_characteristic, Unset):
            product_characteristic = []
            for product_characteristic_item_data in self.product_characteristic:
                product_characteristic_item = product_characteristic_item_data.to_dict()
                product_characteristic.append(product_characteristic_item)



        realizing_resource: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.realizing_resource, Unset):
            realizing_resource = []
            for realizing_resource_item_data in self.realizing_resource:
                realizing_resource_item = realizing_resource_item_data.to_dict()
                realizing_resource.append(realizing_resource_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if href is not UNSET:
            field_dict["href"] = href
        if type_ is not UNSET:
            field_dict["@type"] = type_
        if base_type is not UNSET:
            field_dict["@baseType"] = base_type
        if referred_type is not UNSET:
            field_dict["@referredType"] = referred_type
        if description is not UNSET:
            field_dict["description"] = description
        if status is not UNSET:
            field_dict["status"] = status
        if suspension_takes_effect is not UNSET:
            field_dict["suspensionTakesEffect"] = suspension_takes_effect
        if name is not UNSET:
            field_dict["name"] = name
        if access_service_technology_type is not UNSET:
            field_dict["accessServiceTechnologyType"] = access_service_technology_type
        if is_bundle is not UNSET:
            field_dict["isBundle"] = is_bundle
        if is_customer_visible is not UNSET:
            field_dict["isCustomerVisible"] = is_customer_visible
        if order_date is not UNSET:
            field_dict["orderDate"] = order_date
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if termination_date is not UNSET:
            field_dict["terminationDate"] = termination_date
        if product_serial_number is not UNSET:
            field_dict["productSerialNumber"] = product_serial_number
        if product_term is not UNSET:
            field_dict["productTerm"] = product_term
        if priority_assist is not UNSET:
            field_dict["priorityAssist"] = priority_assist
        if order_sla is not UNSET:
            field_dict["orderSla"] = order_sla
        if end_user_type is not UNSET:
            field_dict["endUserType"] = end_user_type
        if oac_type is not UNSET:
            field_dict["oacType"] = oac_type
        if oac_transient_id is not UNSET:
            field_dict["oacTransientId"] = oac_transient_id
        if bandwidth_profile is not UNSET:
            field_dict["bandwidthProfile"] = bandwidth_profile
        if connected_to_oui is not UNSET:
            field_dict["connectedToOui"] = connected_to_oui
        if oui_type is not UNSET:
            field_dict["ouiType"] = oui_type
        if vlan_mode is not UNSET:
            field_dict["vlanMode"] = vlan_mode
        if speed_and_duplex is not UNSET:
            field_dict["speedAndDuplex"] = speed_and_duplex
        if oui_transient_id is not UNSET:
            field_dict["ouiTransientId"] = oui_transient_id
        if osa_id is not UNSET:
            field_dict["osaId"] = osa_id
        if ovc_type is not UNSET:
            field_dict["ovcType"] = ovc_type
        if tc_1_bandwidth_profile is not UNSET:
            field_dict["tc1BandwidthProfile"] = tc_1_bandwidth_profile
        if tc_2_bandwidth_profile is not UNSET:
            field_dict["tc2BandwidthProfile"] = tc_2_bandwidth_profile
        if tc_4_bandwidth_profile is not UNSET:
            field_dict["tc4BandwidthProfile"] = tc_4_bandwidth_profile
        if tc_4_inclusions is not UNSET:
            field_dict["tc4Inclusions"] = tc_4_inclusions
        if interface_rate is not UNSET:
            field_dict["InterfaceRate"] = interface_rate
        if interface_type is not UNSET:
            field_dict["interfaceType"] = interface_type
        if port_id is not UNSET:
            field_dict["portId"] = port_id
        if vlan is not UNSET:
            field_dict["vlan"] = vlan
        if product_specification is not UNSET:
            field_dict["productSpecification"] = product_specification
        if product_ref is not UNSET:
            field_dict["productRef"] = product_ref
        if place is not UNSET:
            field_dict["place"] = place
        if product_characteristic is not UNSET:
            field_dict["productCharacteristic"] = product_characteristic
        if realizing_resource is not UNSET:
            field_dict["realizingResource"] = realizing_resource

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.opticomm_product_place_item import OpticommProductPlaceItem # noqa: PLC0415
        from ..models.opticomm_product_product_characteristic_item import OpticommProductProductCharacteristicItem # noqa: PLC0415
        from ..models.opticomm_product_product_specification import OpticommProductProductSpecification # noqa: PLC0415
        from ..models.opticomm_product_realizing_resource_item import OpticommProductRealizingResourceItem # noqa: PLC0415
        from ..models.opticomm_product_record import OpticommProductRecord # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        href = d.pop("href", UNSET)

        type_ = d.pop("@type", UNSET)

        base_type = d.pop("@baseType", UNSET)

        referred_type = d.pop("@referredType", UNSET)

        description = d.pop("description", UNSET)

        _status = d.pop("status", UNSET)
        status: OpticommProductStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_opticomm_product_status(_status)




        _suspension_takes_effect = d.pop("suspensionTakesEffect", UNSET)
        suspension_takes_effect: OpticommProductSuspensionTakesEffect | Unset
        if isinstance(_suspension_takes_effect,  Unset):
            suspension_takes_effect = UNSET
        else:
            suspension_takes_effect = check_opticomm_product_suspension_takes_effect(_suspension_takes_effect)




        name = d.pop("name", UNSET)

        access_service_technology_type = d.pop("accessServiceTechnologyType", UNSET)

        is_bundle = d.pop("isBundle", UNSET)

        is_customer_visible = d.pop("isCustomerVisible", UNSET)

        order_date = d.pop("orderDate", UNSET)

        start_date = d.pop("startDate", UNSET)

        termination_date = d.pop("terminationDate", UNSET)

        product_serial_number = d.pop("productSerialNumber", UNSET)

        product_term = d.pop("productTerm", UNSET)

        _priority_assist = d.pop("priorityAssist", UNSET)
        priority_assist: OpticommProductPriorityAssist | Unset
        if isinstance(_priority_assist,  Unset):
            priority_assist = UNSET
        else:
            priority_assist = check_opticomm_product_priority_assist(_priority_assist)




        order_sla = d.pop("orderSla", UNSET)

        _end_user_type = d.pop("endUserType", UNSET)
        end_user_type: OpticommProductEndUserType | Unset
        if isinstance(_end_user_type,  Unset):
            end_user_type = UNSET
        else:
            end_user_type = check_opticomm_product_end_user_type(_end_user_type)




        oac_type = d.pop("oacType", UNSET)

        oac_transient_id = d.pop("oacTransientId", UNSET)

        bandwidth_profile = d.pop("bandwidthProfile", UNSET)

        connected_to_oui = d.pop("connectedToOui", UNSET)

        oui_type = d.pop("ouiType", UNSET)

        vlan_mode = d.pop("vlanMode", UNSET)

        speed_and_duplex = d.pop("speedAndDuplex", UNSET)

        oui_transient_id = d.pop("ouiTransientId", UNSET)

        osa_id = d.pop("osaId", UNSET)

        ovc_type = d.pop("ovcType", UNSET)

        tc_1_bandwidth_profile = d.pop("tc1BandwidthProfile", UNSET)

        tc_2_bandwidth_profile = d.pop("tc2BandwidthProfile", UNSET)

        tc_4_bandwidth_profile = d.pop("tc4BandwidthProfile", UNSET)

        tc_4_inclusions = d.pop("tc4Inclusions", UNSET)

        interface_rate = d.pop("InterfaceRate", UNSET)

        interface_type = d.pop("interfaceType", UNSET)

        port_id = d.pop("portId", UNSET)

        vlan = d.pop("vlan", UNSET)

        _product_specification = d.pop("productSpecification", UNSET)
        product_specification: OpticommProductProductSpecification | Unset
        if isinstance(_product_specification,  Unset):
            product_specification = UNSET
        else:
            product_specification = OpticommProductProductSpecification.from_dict(_product_specification)




        _product_ref = d.pop("productRef", UNSET)
        product_ref: list[OpticommProductRecord] | Unset = UNSET
        if _product_ref is not UNSET:
            product_ref = []
            for product_ref_item_data in _product_ref:
                product_ref_item = OpticommProductRecord.from_dict(product_ref_item_data)



                product_ref.append(product_ref_item)


        _place = d.pop("place", UNSET)
        place: list[OpticommProductPlaceItem] | Unset = UNSET
        if _place is not UNSET:
            place = []
            for place_item_data in _place:
                place_item = OpticommProductPlaceItem.from_dict(place_item_data)



                place.append(place_item)


        _product_characteristic = d.pop("productCharacteristic", UNSET)
        product_characteristic: list[OpticommProductProductCharacteristicItem] | Unset = UNSET
        if _product_characteristic is not UNSET:
            product_characteristic = []
            for product_characteristic_item_data in _product_characteristic:
                product_characteristic_item = OpticommProductProductCharacteristicItem.from_dict(product_characteristic_item_data)



                product_characteristic.append(product_characteristic_item)


        _realizing_resource = d.pop("realizingResource", UNSET)
        realizing_resource: list[OpticommProductRealizingResourceItem] | Unset = UNSET
        if _realizing_resource is not UNSET:
            realizing_resource = []
            for realizing_resource_item_data in _realizing_resource:
                realizing_resource_item = OpticommProductRealizingResourceItem.from_dict(realizing_resource_item_data)



                realizing_resource.append(realizing_resource_item)


        opticomm_product = cls(
            id=id,
            href=href,
            type_=type_,
            base_type=base_type,
            referred_type=referred_type,
            description=description,
            status=status,
            suspension_takes_effect=suspension_takes_effect,
            name=name,
            access_service_technology_type=access_service_technology_type,
            is_bundle=is_bundle,
            is_customer_visible=is_customer_visible,
            order_date=order_date,
            start_date=start_date,
            termination_date=termination_date,
            product_serial_number=product_serial_number,
            product_term=product_term,
            priority_assist=priority_assist,
            order_sla=order_sla,
            end_user_type=end_user_type,
            oac_type=oac_type,
            oac_transient_id=oac_transient_id,
            bandwidth_profile=bandwidth_profile,
            connected_to_oui=connected_to_oui,
            oui_type=oui_type,
            vlan_mode=vlan_mode,
            speed_and_duplex=speed_and_duplex,
            oui_transient_id=oui_transient_id,
            osa_id=osa_id,
            ovc_type=ovc_type,
            tc_1_bandwidth_profile=tc_1_bandwidth_profile,
            tc_2_bandwidth_profile=tc_2_bandwidth_profile,
            tc_4_bandwidth_profile=tc_4_bandwidth_profile,
            tc_4_inclusions=tc_4_inclusions,
            interface_rate=interface_rate,
            interface_type=interface_type,
            port_id=port_id,
            vlan=vlan,
            product_specification=product_specification,
            product_ref=product_ref,
            place=place,
            product_characteristic=product_characteristic,
            realizing_resource=realizing_resource,
        )


        opticomm_product.additional_properties = d
        return opticomm_product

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
