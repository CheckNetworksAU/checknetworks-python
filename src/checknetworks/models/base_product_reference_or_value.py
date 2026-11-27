from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.product_specification_reference import ProductSpecificationReference





T = TypeVar("T", bound="BaseProductReferenceOrValue")



@_attrs_define
class BaseProductReferenceOrValue:
    """ A product, resource or service on an order. The identifier is always present; the remaining fields are those nbn
    returns for the kind of thing it is (a Product Instance, an NTD, a UNI-D port, or an AVC), so a given record carries
    the subset that applies to it.

        Attributes:
            id (str | Unset): Unique identifier of the product
            referred_type (str | Unset):
            product_specification (ProductSpecificationReference | Unset):
            access_service_technology_type (str | Unset): The access technology delivering the service. Example: Fixed
                Wireless.
            order_sla (str | Unset): The Order SLA applied to the order.
            service_restoration_sla (str | Unset): The Service Restoration SLA applied to the service.
            priority_assist (str | Unset): Whether the service carries Priority Assistance. Example: No.
            informed_consent (str | Unset): Whether Informed Consent was recorded for the order. Example: Yes.
            location (str | Unset): Where the NTD is installed. Example: Indoor.
            ntd_type (str | Unset): The NTD type. Example: Internal.
            region (str | Unset): The nbn region the premises sits in. Example: Remote.
            csa_id (str | Unset): The nbn Connectivity Serving Area the premises belongs to.
            uni_type (str | Unset): The UNI type of the port. Example: UNI-D.
            uni_transient_id (str | Unset): The port's label at the premises. Example: UNI-D1.
            port_id (str | Unset): The UNI-D Port number. Example: 1.
            interface_type (str | Unset): The physical interface of the UNI-D port. Example: 10/100/1000BASE-T.
            speed_and_duplex (str | Unset): The negotiated speed and duplex of the UNI-D port.
            vlan_mode (str | Unset): The VLAN mode the service was provisioned with. Example: Default-Mapped.
            avc_type (str | Unset): The AVC type. Example: 1:1.
            avc_transient_id (str | Unset): The AVC's label at the premises. Example: AVC-D1.
            bandwidth_profile (str | Unset): The bandwidth profile provisioned on the AVC. Example: D25_U10_Mbps_TC4_P.
            access_loop_identification (str | Unset): Whether Access Loop Identification is active on the service.
            connected_to_uni (str | Unset): The UNI-D resource this service is delivered over.
     """

    id: str | Unset = UNSET
    referred_type: str | Unset = UNSET
    product_specification: ProductSpecificationReference | Unset = UNSET
    access_service_technology_type: str | Unset = UNSET
    order_sla: str | Unset = UNSET
    service_restoration_sla: str | Unset = UNSET
    priority_assist: str | Unset = UNSET
    informed_consent: str | Unset = UNSET
    location: str | Unset = UNSET
    ntd_type: str | Unset = UNSET
    region: str | Unset = UNSET
    csa_id: str | Unset = UNSET
    uni_type: str | Unset = UNSET
    uni_transient_id: str | Unset = UNSET
    port_id: str | Unset = UNSET
    interface_type: str | Unset = UNSET
    speed_and_duplex: str | Unset = UNSET
    vlan_mode: str | Unset = UNSET
    avc_type: str | Unset = UNSET
    avc_transient_id: str | Unset = UNSET
    bandwidth_profile: str | Unset = UNSET
    access_loop_identification: str | Unset = UNSET
    connected_to_uni: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.product_specification_reference import ProductSpecificationReference # noqa: PLC0415
        id = self.id

        referred_type = self.referred_type

        product_specification: dict[str, Any] | Unset = UNSET
        if not isinstance(self.product_specification, Unset):
            product_specification = self.product_specification.to_dict()

        access_service_technology_type = self.access_service_technology_type

        order_sla = self.order_sla

        service_restoration_sla = self.service_restoration_sla

        priority_assist = self.priority_assist

        informed_consent = self.informed_consent

        location = self.location

        ntd_type = self.ntd_type

        region = self.region

        csa_id = self.csa_id

        uni_type = self.uni_type

        uni_transient_id = self.uni_transient_id

        port_id = self.port_id

        interface_type = self.interface_type

        speed_and_duplex = self.speed_and_duplex

        vlan_mode = self.vlan_mode

        avc_type = self.avc_type

        avc_transient_id = self.avc_transient_id

        bandwidth_profile = self.bandwidth_profile

        access_loop_identification = self.access_loop_identification

        connected_to_uni = self.connected_to_uni


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if referred_type is not UNSET:
            field_dict["@referredType"] = referred_type
        if product_specification is not UNSET:
            field_dict["productSpecification"] = product_specification
        if access_service_technology_type is not UNSET:
            field_dict["accessServiceTechnologyType"] = access_service_technology_type
        if order_sla is not UNSET:
            field_dict["orderSla"] = order_sla
        if service_restoration_sla is not UNSET:
            field_dict["serviceRestorationSla"] = service_restoration_sla
        if priority_assist is not UNSET:
            field_dict["priorityAssist"] = priority_assist
        if informed_consent is not UNSET:
            field_dict["informedConsent"] = informed_consent
        if location is not UNSET:
            field_dict["location"] = location
        if ntd_type is not UNSET:
            field_dict["ntdType"] = ntd_type
        if region is not UNSET:
            field_dict["region"] = region
        if csa_id is not UNSET:
            field_dict["csaId"] = csa_id
        if uni_type is not UNSET:
            field_dict["uniType"] = uni_type
        if uni_transient_id is not UNSET:
            field_dict["uniTransientId"] = uni_transient_id
        if port_id is not UNSET:
            field_dict["portId"] = port_id
        if interface_type is not UNSET:
            field_dict["interfaceType"] = interface_type
        if speed_and_duplex is not UNSET:
            field_dict["speedAndDuplex"] = speed_and_duplex
        if vlan_mode is not UNSET:
            field_dict["vlanMode"] = vlan_mode
        if avc_type is not UNSET:
            field_dict["avcType"] = avc_type
        if avc_transient_id is not UNSET:
            field_dict["avcTransientId"] = avc_transient_id
        if bandwidth_profile is not UNSET:
            field_dict["bandwidthProfile"] = bandwidth_profile
        if access_loop_identification is not UNSET:
            field_dict["accessLoopIdentification"] = access_loop_identification
        if connected_to_uni is not UNSET:
            field_dict["connectedToUni"] = connected_to_uni

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.product_specification_reference import ProductSpecificationReference # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        referred_type = d.pop("@referredType", UNSET)

        _product_specification = d.pop("productSpecification", UNSET)
        product_specification: ProductSpecificationReference | Unset
        if isinstance(_product_specification,  Unset):
            product_specification = UNSET
        else:
            product_specification = ProductSpecificationReference.from_dict(_product_specification)




        access_service_technology_type = d.pop("accessServiceTechnologyType", UNSET)

        order_sla = d.pop("orderSla", UNSET)

        service_restoration_sla = d.pop("serviceRestorationSla", UNSET)

        priority_assist = d.pop("priorityAssist", UNSET)

        informed_consent = d.pop("informedConsent", UNSET)

        location = d.pop("location", UNSET)

        ntd_type = d.pop("ntdType", UNSET)

        region = d.pop("region", UNSET)

        csa_id = d.pop("csaId", UNSET)

        uni_type = d.pop("uniType", UNSET)

        uni_transient_id = d.pop("uniTransientId", UNSET)

        port_id = d.pop("portId", UNSET)

        interface_type = d.pop("interfaceType", UNSET)

        speed_and_duplex = d.pop("speedAndDuplex", UNSET)

        vlan_mode = d.pop("vlanMode", UNSET)

        avc_type = d.pop("avcType", UNSET)

        avc_transient_id = d.pop("avcTransientId", UNSET)

        bandwidth_profile = d.pop("bandwidthProfile", UNSET)

        access_loop_identification = d.pop("accessLoopIdentification", UNSET)

        connected_to_uni = d.pop("connectedToUni", UNSET)

        base_product_reference_or_value = cls(
            id=id,
            referred_type=referred_type,
            product_specification=product_specification,
            access_service_technology_type=access_service_technology_type,
            order_sla=order_sla,
            service_restoration_sla=service_restoration_sla,
            priority_assist=priority_assist,
            informed_consent=informed_consent,
            location=location,
            ntd_type=ntd_type,
            region=region,
            csa_id=csa_id,
            uni_type=uni_type,
            uni_transient_id=uni_transient_id,
            port_id=port_id,
            interface_type=interface_type,
            speed_and_duplex=speed_and_duplex,
            vlan_mode=vlan_mode,
            avc_type=avc_type,
            avc_transient_id=avc_transient_id,
            bandwidth_profile=bandwidth_profile,
            access_loop_identification=access_loop_identification,
            connected_to_uni=connected_to_uni,
        )


        base_product_reference_or_value.additional_properties = d
        return base_product_reference_or_value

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
