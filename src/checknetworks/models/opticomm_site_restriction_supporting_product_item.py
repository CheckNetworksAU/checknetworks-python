from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="OpticommSiteRestrictionSupportingProductItem")



@_attrs_define
class OpticommSiteRestrictionSupportingProductItem:
    """ 
        Attributes:
            id (str | Unset):
            service_provider_id (str | Unset):
            resource_ref (str | Unset):
            type_ (str | Unset):
            base_type (str | Unset):
            schema_location (str | Unset):
     """

    id: str | Unset = UNSET
    service_provider_id: str | Unset = UNSET
    resource_ref: str | Unset = UNSET
    type_: str | Unset = UNSET
    base_type: str | Unset = UNSET
    schema_location: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        service_provider_id = self.service_provider_id

        resource_ref = self.resource_ref

        type_ = self.type_

        base_type = self.base_type

        schema_location = self.schema_location


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if service_provider_id is not UNSET:
            field_dict["serviceProviderId"] = service_provider_id
        if resource_ref is not UNSET:
            field_dict["resourceRef"] = resource_ref
        if type_ is not UNSET:
            field_dict["@type"] = type_
        if base_type is not UNSET:
            field_dict["@baseType"] = base_type
        if schema_location is not UNSET:
            field_dict["@schemaLocation"] = schema_location

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        service_provider_id = d.pop("serviceProviderId", UNSET)

        resource_ref = d.pop("resourceRef", UNSET)

        type_ = d.pop("@type", UNSET)

        base_type = d.pop("@baseType", UNSET)

        schema_location = d.pop("@schemaLocation", UNSET)

        opticomm_site_restriction_supporting_product_item = cls(
            id=id,
            service_provider_id=service_provider_id,
            resource_ref=resource_ref,
            type_=type_,
            base_type=base_type,
            schema_location=schema_location,
        )


        opticomm_site_restriction_supporting_product_item.additional_properties = d
        return opticomm_site_restriction_supporting_product_item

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
