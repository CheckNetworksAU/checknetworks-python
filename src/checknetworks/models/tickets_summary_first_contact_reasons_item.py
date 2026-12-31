from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.first_contact_reason_type_1 import check_first_contact_reason_type_1
from ..models.first_contact_reason_type_1 import FirstContactReasonType1
from ..models.first_contact_reason_type_2_type_1 import check_first_contact_reason_type_2_type_1
from ..models.first_contact_reason_type_2_type_1 import FirstContactReasonType2Type1
from ..models.first_contact_reason_type_3_type_1 import check_first_contact_reason_type_3_type_1
from ..models.first_contact_reason_type_3_type_1 import FirstContactReasonType3Type1
from typing import cast






T = TypeVar("T", bound="TicketsSummaryFirstContactReasonsItem")



@_attrs_define
class TicketsSummaryFirstContactReasonsItem:
    """ 
        Attributes:
            reason (FirstContactReasonType1 | FirstContactReasonType2Type1 | FirstContactReasonType3Type1 | None): Why an
                end user's enquiry was not resolved at first contact. `more_information`: you needed more from them.
                `investigation`: it took time to investigate. `another_party`: another team or a supplier was needed.
                `answer_did_not_resolve`: the first answer didn't resolve it. `new_question`: they asked something else. Null
                when none is recorded. Example: more_information.
            count (int):
     """

    reason: FirstContactReasonType1 | FirstContactReasonType2Type1 | FirstContactReasonType3Type1 | None
    count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        reason: None | str
        if isinstance(self.reason, str):
            reason = self.reason
        elif isinstance(self.reason, str):
            reason = self.reason
        elif isinstance(self.reason, str):
            reason = self.reason
        else:
            reason = self.reason

        count = self.count


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "reason": reason,
            "count": count,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_reason(data: object) -> FirstContactReasonType1 | FirstContactReasonType2Type1 | FirstContactReasonType3Type1 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_first_contact_reason_type_1 = check_first_contact_reason_type_1(data)



                return componentsschemas_first_contact_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_first_contact_reason_type_2_type_1 = check_first_contact_reason_type_2_type_1(data)



                return componentsschemas_first_contact_reason_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_first_contact_reason_type_3_type_1 = check_first_contact_reason_type_3_type_1(data)



                return componentsschemas_first_contact_reason_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FirstContactReasonType1 | FirstContactReasonType2Type1 | FirstContactReasonType3Type1 | None, data)

        reason = _parse_reason(d.pop("reason"))


        count = d.pop("count")

        tickets_summary_first_contact_reasons_item = cls(
            reason=reason,
            count=count,
        )


        tickets_summary_first_contact_reasons_item.additional_properties = d
        return tickets_summary_first_contact_reasons_item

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
