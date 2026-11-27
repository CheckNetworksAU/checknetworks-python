from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.end_user_safety_record import EndUserSafetyRecord





T = TypeVar("T", bound="RecordEndUserSafetySupportAdvisedResponse200")



@_attrs_define
class RecordEndUserSafetySupportAdvisedResponse200:
    """ 
        Attributes:
            result (EndUserSafetyRecord | Unset): A family violence safety record on an end user (F2025L00664). Legal
                obligations attach to this data. See the End users safety help page. While
                a record is active with `suppressContactDisclosure`, the end user's
                contacts are masked on every other read. The record's own safe contacts
                are the safe number, email and postal address. They are masked on every
                read of the record, this one included. `safeContactNumber`,
                `safeContactEmail` and `safePostalAddress` are always null here.
                `safeContactsMasked` says whether any is recorded. Only
                `POST /end-users/{endUser}/safety-records/{recordId}/safe-contacts/reveal`
                returns them.
     """

    result: EndUserSafetyRecord | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.end_user_safety_record import EndUserSafetyRecord # noqa: PLC0415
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
        from ..models.end_user_safety_record import EndUserSafetyRecord # noqa: PLC0415
        d = dict(src_dict)
        _result = d.pop("result", UNSET)
        result: EndUserSafetyRecord | Unset
        if isinstance(_result,  Unset):
            result = UNSET
        else:
            result = EndUserSafetyRecord.from_dict(_result)




        record_end_user_safety_support_advised_response_200 = cls(
            result=result,
        )


        record_end_user_safety_support_advised_response_200.additional_properties = d
        return record_end_user_safety_support_advised_response_200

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
