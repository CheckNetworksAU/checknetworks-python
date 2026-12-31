from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_ticket_outage_complaint_notice_body_method import check_post_ticket_outage_complaint_notice_body_method
from ..models.post_ticket_outage_complaint_notice_body_method import PostTicketOutageComplaintNoticeBodyMethod
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PostTicketOutageComplaintNoticeBody")



@_attrs_define
class PostTicketOutageComplaintNoticeBody:
    """ 
        Attributes:
            method (PostTicketOutageComplaintNoticeBodyMethod | Unset): `email` sends our email now. Any other value records
                that you gave them the notice that way. Default: 'email'.
     """

    method: PostTicketOutageComplaintNoticeBodyMethod | Unset = 'email'
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        method: str | Unset = UNSET
        if not isinstance(self.method, Unset):
            method = self.method



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if method is not UNSET:
            field_dict["method"] = method

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _method = d.pop("method", UNSET)
        method: PostTicketOutageComplaintNoticeBodyMethod | Unset
        if isinstance(_method,  Unset):
            method = UNSET
        else:
            method = check_post_ticket_outage_complaint_notice_body_method(_method)




        post_ticket_outage_complaint_notice_body = cls(
            method=method,
        )


        post_ticket_outage_complaint_notice_body.additional_properties = d
        return post_ticket_outage_complaint_notice_body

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
