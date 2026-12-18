from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_colocation_remote_hands_body_priority import check_create_colocation_remote_hands_body_priority
from ..models.create_colocation_remote_hands_body_priority import CreateColocationRemoteHandsBodyPriority
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CreateColocationRemoteHandsBody")



@_attrs_define
class CreateColocationRemoteHandsBody:
    """ 
        Attributes:
            description (str): The work needed at the rack.
            priority (CreateColocationRemoteHandsBodyPriority | Unset):  Default: 'normal'.
            accept_charge (bool | Unset): Accept your listed remote-hands rate, the answer's `priceExGst`, for this request.
                Only when your price books set one: otherwise `422`. Default: False.
     """

    description: str
    priority: CreateColocationRemoteHandsBodyPriority | Unset = 'normal'
    accept_charge: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        description = self.description

        priority: str | Unset = UNSET
        if not isinstance(self.priority, Unset):
            priority = self.priority


        accept_charge = self.accept_charge


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "description": description,
        })
        if priority is not UNSET:
            field_dict["priority"] = priority
        if accept_charge is not UNSET:
            field_dict["acceptCharge"] = accept_charge

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        description = d.pop("description")

        _priority = d.pop("priority", UNSET)
        priority: CreateColocationRemoteHandsBodyPriority | Unset
        if isinstance(_priority,  Unset):
            priority = UNSET
        else:
            priority = check_create_colocation_remote_hands_body_priority(_priority)




        accept_charge = d.pop("acceptCharge", UNSET)

        create_colocation_remote_hands_body = cls(
            description=description,
            priority=priority,
            accept_charge=accept_charge,
        )


        create_colocation_remote_hands_body.additional_properties = d
        return create_colocation_remote_hands_body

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
