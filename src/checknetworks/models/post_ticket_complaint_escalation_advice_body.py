from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.complaint_contact_method import check_complaint_contact_method
from ..models.complaint_contact_method import ComplaintContactMethod
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PostTicketComplaintEscalationAdviceBody")



@_attrs_define
class PostTicketComplaintEscalationAdviceBody:
    """ 
        Attributes:
            method (ComplaintContactMethod): How the consumer was contacted, or how they told you. Example: phone.
            body (None | str | Unset): What the email says. Left out, we write it, with your published complaints process
                and contact details.
     """

    method: ComplaintContactMethod
    body: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        method: str = self.method

        body: None | str | Unset
        if isinstance(self.body, Unset):
            body = UNSET
        else:
            body = self.body


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "method": method,
        })
        if body is not UNSET:
            field_dict["body"] = body

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        method = check_complaint_contact_method(d.pop("method"))




        def _parse_body(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        body = _parse_body(d.pop("body", UNSET))


        post_ticket_complaint_escalation_advice_body = cls(
            method=method,
            body=body,
        )


        post_ticket_complaint_escalation_advice_body.additional_properties = d
        return post_ticket_complaint_escalation_advice_body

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
