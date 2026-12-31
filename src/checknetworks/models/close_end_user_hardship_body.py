from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.close_end_user_hardship_body_end_reason_type_1 import check_close_end_user_hardship_body_end_reason_type_1
from ..models.close_end_user_hardship_body_end_reason_type_1 import CloseEndUserHardshipBodyEndReasonType1
from ..models.close_end_user_hardship_body_end_reason_type_2_type_1 import check_close_end_user_hardship_body_end_reason_type_2_type_1
from ..models.close_end_user_hardship_body_end_reason_type_2_type_1 import CloseEndUserHardshipBodyEndReasonType2Type1
from ..models.close_end_user_hardship_body_end_reason_type_3_type_1 import check_close_end_user_hardship_body_end_reason_type_3_type_1
from ..models.close_end_user_hardship_body_end_reason_type_3_type_1 import CloseEndUserHardshipBodyEndReasonType3Type1
from ..models.close_end_user_hardship_body_status import check_close_end_user_hardship_body_status
from ..models.close_end_user_hardship_body_status import CloseEndUserHardshipBodyStatus
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CloseEndUserHardshipBody")



@_attrs_define
class CloseEndUserHardshipBody:
    """ 
        Attributes:
            status (CloseEndUserHardshipBodyStatus):
            reason (None | str | Unset): Needed with `declined`, and with an `endReason` of `customer_request` or
                `recorded_in_error`.
            end_reason (CloseEndUserHardshipBodyEndReasonType1 | CloseEndUserHardshipBodyEndReasonType2Type1 |
                CloseEndUserHardshipBodyEndReasonType3Type1 | None | Unset): Needed with `cancelled`. `not_kept` is only for an
                `active` arrangement.
     """

    status: CloseEndUserHardshipBodyStatus
    reason: None | str | Unset = UNSET
    end_reason: CloseEndUserHardshipBodyEndReasonType1 | CloseEndUserHardshipBodyEndReasonType2Type1 | CloseEndUserHardshipBodyEndReasonType3Type1 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        status: str = self.status

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        end_reason: None | str | Unset
        if isinstance(self.end_reason, Unset):
            end_reason = UNSET
        elif isinstance(self.end_reason, str):
            end_reason = self.end_reason
        elif isinstance(self.end_reason, str):
            end_reason = self.end_reason
        elif isinstance(self.end_reason, str):
            end_reason = self.end_reason
        else:
            end_reason = self.end_reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
        })
        if reason is not UNSET:
            field_dict["reason"] = reason
        if end_reason is not UNSET:
            field_dict["endReason"] = end_reason

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = check_close_end_user_hardship_body_status(d.pop("status"))




        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        def _parse_end_reason(data: object) -> CloseEndUserHardshipBodyEndReasonType1 | CloseEndUserHardshipBodyEndReasonType2Type1 | CloseEndUserHardshipBodyEndReasonType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_reason_type_1 = check_close_end_user_hardship_body_end_reason_type_1(data)



                return end_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_reason_type_2_type_1 = check_close_end_user_hardship_body_end_reason_type_2_type_1(data)



                return end_reason_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_reason_type_3_type_1 = check_close_end_user_hardship_body_end_reason_type_3_type_1(data)



                return end_reason_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CloseEndUserHardshipBodyEndReasonType1 | CloseEndUserHardshipBodyEndReasonType2Type1 | CloseEndUserHardshipBodyEndReasonType3Type1 | None | Unset, data)

        end_reason = _parse_end_reason(d.pop("endReason", UNSET))


        close_end_user_hardship_body = cls(
            status=status,
            reason=reason,
            end_reason=end_reason,
        )


        close_end_user_hardship_body.additional_properties = d
        return close_end_user_hardship_body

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
