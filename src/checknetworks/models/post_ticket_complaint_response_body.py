from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_ticket_complaint_response_body_response import check_post_ticket_complaint_response_body_response
from ..models.post_ticket_complaint_response_body_response import PostTicketComplaintResponseBodyResponse
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PostTicketComplaintResponseBody")



@_attrs_define
class PostTicketComplaintResponseBody:
    """ 
        Attributes:
            response (PostTicketComplaintResponseBodyResponse):  Example: accepted.
            reason (None | str | Unset): The reason they gave.
            in_writing (bool | Unset): They asked for the resolution in writing, which you owe them within 5 working days.
                Default: False.
            agreed_actions (None | str | Unset): What was agreed. Left out, what is recorded stays.
     """

    response: PostTicketComplaintResponseBodyResponse
    reason: None | str | Unset = UNSET
    in_writing: bool | Unset = False
    agreed_actions: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        response: str = self.response

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        in_writing = self.in_writing

        agreed_actions: None | str | Unset
        if isinstance(self.agreed_actions, Unset):
            agreed_actions = UNSET
        else:
            agreed_actions = self.agreed_actions


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "response": response,
        })
        if reason is not UNSET:
            field_dict["reason"] = reason
        if in_writing is not UNSET:
            field_dict["inWriting"] = in_writing
        if agreed_actions is not UNSET:
            field_dict["agreedActions"] = agreed_actions

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        response = check_post_ticket_complaint_response_body_response(d.pop("response"))




        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        in_writing = d.pop("inWriting", UNSET)

        def _parse_agreed_actions(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        agreed_actions = _parse_agreed_actions(d.pop("agreedActions", UNSET))


        post_ticket_complaint_response_body = cls(
            response=response,
            reason=reason,
            in_writing=in_writing,
            agreed_actions=agreed_actions,
        )


        post_ticket_complaint_response_body.additional_properties = d
        return post_ticket_complaint_response_body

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
