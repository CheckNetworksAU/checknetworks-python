from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.service_type_layer import check_service_type_layer
from ..models.service_type_layer import ServiceTypeLayer
from ..models.service_type_name import check_service_type_name
from ..models.service_type_name import ServiceTypeName
from ..models.service_type_product_type import check_service_type_product_type
from ..models.service_type_product_type import ServiceTypeProductType
from ..models.service_type_protocol import check_service_type_protocol
from ..models.service_type_protocol import ServiceTypeProtocol
from ..models.service_type_vlan_mode import check_service_type_vlan_mode
from ..models.service_type_vlan_mode import ServiceTypeVlanMode
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ServiceType")



@_attrs_define
class ServiceType:
    """ 
        Attributes:
            name (ServiceTypeName | Unset): Name of the Service Type, as Kinetix names it. Example: Layer 3 - IPoE.
            layer (ServiceTypeLayer | Unset): OSI Layer the Service operates on
            protocol (ServiceTypeProtocol | Unset): Session protocol of the Service Type.
            product_type (ServiceTypeProductType | Unset): Product Type of the Service
            vlan_mode (ServiceTypeVlanMode | Unset): How the service's VLAN is presented at the NTD. Example: Default-
                Mapped.
            requires_vlan (bool | Unset): Whether an order of this type must give a VLAN.
            requires_review (bool | Unset): Whether an order of this type is reviewed before it is placed.
     """

    name: ServiceTypeName | Unset = UNSET
    layer: ServiceTypeLayer | Unset = UNSET
    protocol: ServiceTypeProtocol | Unset = UNSET
    product_type: ServiceTypeProductType | Unset = UNSET
    vlan_mode: ServiceTypeVlanMode | Unset = UNSET
    requires_vlan: bool | Unset = UNSET
    requires_review: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name: str | Unset = UNSET
        if not isinstance(self.name, Unset):
            name = self.name


        layer: str | Unset = UNSET
        if not isinstance(self.layer, Unset):
            layer = self.layer


        protocol: str | Unset = UNSET
        if not isinstance(self.protocol, Unset):
            protocol = self.protocol


        product_type: str | Unset = UNSET
        if not isinstance(self.product_type, Unset):
            product_type = self.product_type


        vlan_mode: str | Unset = UNSET
        if not isinstance(self.vlan_mode, Unset):
            vlan_mode = self.vlan_mode


        requires_vlan = self.requires_vlan

        requires_review = self.requires_review


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if layer is not UNSET:
            field_dict["layer"] = layer
        if protocol is not UNSET:
            field_dict["protocol"] = protocol
        if product_type is not UNSET:
            field_dict["productType"] = product_type
        if vlan_mode is not UNSET:
            field_dict["vlanMode"] = vlan_mode
        if requires_vlan is not UNSET:
            field_dict["requiresVlan"] = requires_vlan
        if requires_review is not UNSET:
            field_dict["requiresReview"] = requires_review

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _name = d.pop("name", UNSET)
        name: ServiceTypeName | Unset
        if isinstance(_name,  Unset):
            name = UNSET
        else:
            name = check_service_type_name(_name)




        _layer = d.pop("layer", UNSET)
        layer: ServiceTypeLayer | Unset
        if isinstance(_layer,  Unset):
            layer = UNSET
        else:
            layer = check_service_type_layer(_layer)




        _protocol = d.pop("protocol", UNSET)
        protocol: ServiceTypeProtocol | Unset
        if isinstance(_protocol,  Unset):
            protocol = UNSET
        else:
            protocol = check_service_type_protocol(_protocol)




        _product_type = d.pop("productType", UNSET)
        product_type: ServiceTypeProductType | Unset
        if isinstance(_product_type,  Unset):
            product_type = UNSET
        else:
            product_type = check_service_type_product_type(_product_type)




        _vlan_mode = d.pop("vlanMode", UNSET)
        vlan_mode: ServiceTypeVlanMode | Unset
        if isinstance(_vlan_mode,  Unset):
            vlan_mode = UNSET
        else:
            vlan_mode = check_service_type_vlan_mode(_vlan_mode)




        requires_vlan = d.pop("requiresVlan", UNSET)

        requires_review = d.pop("requiresReview", UNSET)

        service_type = cls(
            name=name,
            layer=layer,
            protocol=protocol,
            product_type=product_type,
            vlan_mode=vlan_mode,
            requires_vlan=requires_vlan,
            requires_review=requires_review,
        )


        service_type.additional_properties = d
        return service_type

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
