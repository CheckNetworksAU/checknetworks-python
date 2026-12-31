from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.complaint_cause_type_1 import check_complaint_cause_type_1
from ..models.complaint_cause_type_1 import ComplaintCauseType1
from ..models.complaint_cause_type_2_type_1 import check_complaint_cause_type_2_type_1
from ..models.complaint_cause_type_2_type_1 import ComplaintCauseType2Type1
from ..models.complaint_cause_type_3_type_1 import check_complaint_cause_type_3_type_1
from ..models.complaint_cause_type_3_type_1 import ComplaintCauseType3Type1
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PostTicketOutageComplaintCloseBody")



@_attrs_define
class PostTicketOutageComplaintCloseBody:
    """ 
        Attributes:
            cause (ComplaintCauseType1 | ComplaintCauseType2Type1 | ComplaintCauseType3Type1 | None | Unset): What caused
                the complaint, for the quarterly analysis you must do. `billing`: a wrong charge, credit or payment. `fault`: a
                service fault or outage. `connection`: a late or failed connection, change or number transfer. `contract`: what
                was promised or explained, or a cancellation. `customer_service`: how they were treated. `credit`: a credit
                check, debt collection, hardship or disconnection. `privacy`: their personal information, or a scam. Null until
                you choose one. Example: fault.
     """

    cause: ComplaintCauseType1 | ComplaintCauseType2Type1 | ComplaintCauseType3Type1 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        cause: None | str | Unset
        if isinstance(self.cause, Unset):
            cause = UNSET
        elif isinstance(self.cause, str):
            cause = self.cause
        elif isinstance(self.cause, str):
            cause = self.cause
        elif isinstance(self.cause, str):
            cause = self.cause
        else:
            cause = self.cause


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if cause is not UNSET:
            field_dict["cause"] = cause

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_cause(data: object) -> ComplaintCauseType1 | ComplaintCauseType2Type1 | ComplaintCauseType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_complaint_cause_type_1 = check_complaint_cause_type_1(data)



                return componentsschemas_complaint_cause_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_complaint_cause_type_2_type_1 = check_complaint_cause_type_2_type_1(data)



                return componentsschemas_complaint_cause_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_complaint_cause_type_3_type_1 = check_complaint_cause_type_3_type_1(data)



                return componentsschemas_complaint_cause_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ComplaintCauseType1 | ComplaintCauseType2Type1 | ComplaintCauseType3Type1 | None | Unset, data)

        cause = _parse_cause(d.pop("cause", UNSET))


        post_ticket_outage_complaint_close_body = cls(
            cause=cause,
        )


        post_ticket_outage_complaint_close_body.additional_properties = d
        return post_ticket_outage_complaint_close_body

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
