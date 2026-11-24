from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_number_response_200_result_emergency_address_change_status import check_update_number_response_200_result_emergency_address_change_status
from ..models.update_number_response_200_result_emergency_address_change_status import UpdateNumberResponse200ResultEmergencyAddressChangeStatus
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="UpdateNumberResponse200ResultEmergencyAddressChange")



@_attrs_define
class UpdateNumberResponse200ResultEmergencyAddressChange:
    """ Present when the request changed the emergency address of a number in use: the IPND record is updated shortly after,
    and `emergencyAddressId` shows the new address once it is.

        Attributes:
            status (UpdateNumberResponse200ResultEmergencyAddressChangeStatus):
            emergency_address_id (UUID): The address the number is moving to.
     """

    status: UpdateNumberResponse200ResultEmergencyAddressChangeStatus
    emergency_address_id: UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        status: str = self.status

        emergency_address_id = str(self.emergency_address_id)


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
            "emergencyAddressId": emergency_address_id,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = check_update_number_response_200_result_emergency_address_change_status(d.pop("status"))




        emergency_address_id = UUID(d.pop("emergencyAddressId"))




        update_number_response_200_result_emergency_address_change = cls(
            status=status,
            emergency_address_id=emergency_address_id,
        )


        update_number_response_200_result_emergency_address_change.additional_properties = d
        return update_number_response_200_result_emergency_address_change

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
