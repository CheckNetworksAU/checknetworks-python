from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.end_user import EndUser





T = TypeVar("T", bound="ReactivateEndUserResponse200")



@_attrs_define
class ReactivateEndUserResponse200:
    """ 
        Attributes:
            result (EndUser | Unset): One of your end users. This is a customer of yours who uses your services.
                Its number (`endUser`) names it, and every other end-user call takes that
                number.

                **Family violence safety.** While an active safety record suppresses the
                end user's contact details, `contactsMasked` is true and the contacts and
                both addresses are null, exactly as the portal masks them. Only
                `POST /end-users/{endUser}/contacts/reveal` returns them. It needs the
                `safety:read` scope, and we audit every reveal.
     """

    result: EndUser | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.end_user import EndUser # noqa: PLC0415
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
        from ..models.end_user import EndUser # noqa: PLC0415
        d = dict(src_dict)
        _result = d.pop("result", UNSET)
        result: EndUser | Unset
        if isinstance(_result,  Unset):
            result = UNSET
        else:
            result = EndUser.from_dict(_result)




        reactivate_end_user_response_200 = cls(
            result=result,
        )


        reactivate_end_user_response_200.additional_properties = d
        return reactivate_end_user_response_200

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
