from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.complaint_contact_method import check_complaint_contact_method
from ..models.complaint_contact_method import ComplaintContactMethod
from typing import cast
import datetime






T = TypeVar("T", bound="PostTicketComplaintDelayBody")



@_attrs_define
class PostTicketComplaintDelayBody:
    """ 
        Attributes:
            cause (str): Why it is taking longer. Your end user is told this. Example: We are waiting for the carrier's test
                results..
            new_date (datetime.date): The day you now expect to resolve it by. Example: 2027-02-05.
            method (ComplaintContactMethod): How the consumer was contacted, or how they told you. Example: phone.
     """

    cause: str
    new_date: datetime.date
    method: ComplaintContactMethod
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        cause = self.cause

        new_date = self.new_date.isoformat()

        method: str = self.method


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "cause": cause,
            "newDate": new_date,
            "method": method,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cause = d.pop("cause")

        new_date = datetime.date.fromisoformat(d.pop("newDate"))




        method = check_complaint_contact_method(d.pop("method"))




        post_ticket_complaint_delay_body = cls(
            cause=cause,
            new_date=new_date,
            method=method,
        )


        post_ticket_complaint_delay_body.additional_properties = d
        return post_ticket_complaint_delay_body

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
