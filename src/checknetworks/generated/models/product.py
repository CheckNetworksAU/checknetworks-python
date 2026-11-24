from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.product_specification import ProductSpecification





T = TypeVar("T", bound="Product")



@_attrs_define
class Product:
    """ 
        Attributes:
            id (str | Unset):
            avc_type (str | Unset):
            avc_transient_id (str | Unset):
            bandwidth_profile (str | Unset):
            access_loop_identification (str | Unset):
            connected_to_uni (str | Unset):
            access_technology_type (str | Unset):
            product_specification (ProductSpecification | Unset):
            type_ (str | Unset):
            base_type (str | Unset):
     """

    id: str | Unset = UNSET
    avc_type: str | Unset = UNSET
    avc_transient_id: str | Unset = UNSET
    bandwidth_profile: str | Unset = UNSET
    access_loop_identification: str | Unset = UNSET
    connected_to_uni: str | Unset = UNSET
    access_technology_type: str | Unset = UNSET
    product_specification: ProductSpecification | Unset = UNSET
    type_: str | Unset = UNSET
    base_type: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.product_specification import ProductSpecification # noqa: PLC0415
        id = self.id

        avc_type = self.avc_type

        avc_transient_id = self.avc_transient_id

        bandwidth_profile = self.bandwidth_profile

        access_loop_identification = self.access_loop_identification

        connected_to_uni = self.connected_to_uni

        access_technology_type = self.access_technology_type

        product_specification: dict[str, Any] | Unset = UNSET
        if not isinstance(self.product_specification, Unset):
            product_specification = self.product_specification.to_dict()

        type_ = self.type_

        base_type = self.base_type


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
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
        if access_technology_type is not UNSET:
            field_dict["accessTechnologyType"] = access_technology_type
        if product_specification is not UNSET:
            field_dict["productSpecification"] = product_specification
        if type_ is not UNSET:
            field_dict["@type"] = type_
        if base_type is not UNSET:
            field_dict["@baseType"] = base_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.product_specification import ProductSpecification # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        avc_type = d.pop("avcType", UNSET)

        avc_transient_id = d.pop("avcTransientId", UNSET)

        bandwidth_profile = d.pop("bandwidthProfile", UNSET)

        access_loop_identification = d.pop("accessLoopIdentification", UNSET)

        connected_to_uni = d.pop("connectedToUni", UNSET)

        access_technology_type = d.pop("accessTechnologyType", UNSET)

        _product_specification = d.pop("productSpecification", UNSET)
        product_specification: ProductSpecification | Unset
        if isinstance(_product_specification,  Unset):
            product_specification = UNSET
        else:
            product_specification = ProductSpecification.from_dict(_product_specification)




        type_ = d.pop("@type", UNSET)

        base_type = d.pop("@baseType", UNSET)

        product = cls(
            id=id,
            avc_type=avc_type,
            avc_transient_id=avc_transient_id,
            bandwidth_profile=bandwidth_profile,
            access_loop_identification=access_loop_identification,
            connected_to_uni=connected_to_uni,
            access_technology_type=access_technology_type,
            product_specification=product_specification,
            type_=type_,
            base_type=base_type,
        )


        product.additional_properties = d
        return product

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
