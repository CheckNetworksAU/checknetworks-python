from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.supporting_product_reference_priority_assist import check_supporting_product_reference_priority_assist
from ..models.supporting_product_reference_priority_assist import SupportingProductReferencePriorityAssist
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="SupportingProductReference")



@_attrs_define
class SupportingProductReference:
    """ A service already at the location.

        Attributes:
            id (str | Unset): The service's Product Instance ID (PRI). Example: PRI000000000001.
            priority_assist (SupportingProductReferencePriorityAssist | Unset): Priority Assist. The value will be either
                "Yes" or "No". This field is not mandatory. Example: No.
            service_provider_id (str | Unset): Service Provider ID. The Eligible Party Identifier will be sent in Service
                Provider ID. (type="Product Instance ownership")
            resource_ref (list[str] | Unset):
     """

    id: str | Unset = UNSET
    priority_assist: SupportingProductReferencePriorityAssist | Unset = UNSET
    service_provider_id: str | Unset = UNSET
    resource_ref: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        priority_assist: str | Unset = UNSET
        if not isinstance(self.priority_assist, Unset):
            priority_assist = self.priority_assist


        service_provider_id = self.service_provider_id

        resource_ref: list[str] | Unset = UNSET
        if not isinstance(self.resource_ref, Unset):
            resource_ref = self.resource_ref




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if priority_assist is not UNSET:
            field_dict["priorityAssist"] = priority_assist
        if service_provider_id is not UNSET:
            field_dict["serviceProviderId"] = service_provider_id
        if resource_ref is not UNSET:
            field_dict["resourceRef"] = resource_ref

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _priority_assist = d.pop("priorityAssist", UNSET)
        priority_assist: SupportingProductReferencePriorityAssist | Unset
        if isinstance(_priority_assist,  Unset):
            priority_assist = UNSET
        else:
            priority_assist = check_supporting_product_reference_priority_assist(_priority_assist)




        service_provider_id = d.pop("serviceProviderId", UNSET)

        resource_ref = cast(list[str], d.pop("resourceRef", UNSET))


        supporting_product_reference = cls(
            id=id,
            priority_assist=priority_assist,
            service_provider_id=service_provider_id,
            resource_ref=resource_ref,
        )


        supporting_product_reference.additional_properties = d
        return supporting_product_reference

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
