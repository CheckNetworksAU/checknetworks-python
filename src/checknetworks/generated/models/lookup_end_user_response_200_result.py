from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.lookup_end_user_response_200_result_status import check_lookup_end_user_response_200_result_status
from ..models.lookup_end_user_response_200_result_status import LookupEndUserResponse200ResultStatus
from typing import cast






T = TypeVar("T", bound="LookupEndUserResponse200Result")



@_attrs_define
class LookupEndUserResponse200Result:
    """ 
        Attributes:
            end_user (str):  Example: 820412.
            name (str):
            status (LookupEndUserResponse200ResultStatus):
            contacts_masked (bool): True while a family violence safety record withholds their contacts. Read the end user
                with care.
     """

    end_user: str
    name: str
    status: LookupEndUserResponse200ResultStatus
    contacts_masked: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        end_user = self.end_user

        name = self.name

        status: str = self.status

        contacts_masked = self.contacts_masked


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "endUser": end_user,
            "name": name,
            "status": status,
            "contactsMasked": contacts_masked,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        end_user = d.pop("endUser")

        name = d.pop("name")

        status = check_lookup_end_user_response_200_result_status(d.pop("status"))




        contacts_masked = d.pop("contactsMasked")

        lookup_end_user_response_200_result = cls(
            end_user=end_user,
            name=name,
            status=status,
            contacts_masked=contacts_masked,
        )


        lookup_end_user_response_200_result.additional_properties = d
        return lookup_end_user_response_200_result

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
