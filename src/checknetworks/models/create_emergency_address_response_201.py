from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.emergency_address import EmergencyAddress





T = TypeVar("T", bound="CreateEmergencyAddressResponse201")



@_attrs_define
class CreateEmergencyAddressResponse201:
    """ 
        Attributes:
            result (EmergencyAddress | Unset): The address emergency services get for a number, with the customer it is
                listed under. In Australia (`country` `AU`) this is the number's IPND (Integrated Public Number Database)
                listing. Every Australian number needs one linked before it can be routed; the fields and their lengths are the
                IPND's own. In New Zealand (`country` `NZ`) it is the address where the service is used, which we send to New
                Zealand's emergency location register. Every New Zealand landline or mobile number needs one before it goes into
                service; an 0800 or 0508 number takes none. A number takes an address in its own country only. Link a number to
                an address with `emergencyAddressId` on `PATCH /numbers/{number}`.
     """

    result: EmergencyAddress | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.emergency_address import EmergencyAddress # noqa: PLC0415
        result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if result is not UNSET:
            field_dict["result"] = result

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.emergency_address import EmergencyAddress # noqa: PLC0415
        d = dict(src_dict)
        _result = d.pop("result", UNSET)
        result: EmergencyAddress | Unset
        if isinstance(_result,  Unset):
            result = UNSET
        else:
            result = EmergencyAddress.from_dict(_result)




        create_emergency_address_response_201 = cls(
            result=result,
        )


        create_emergency_address_response_201.additional_properties = d
        return create_emergency_address_response_201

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
