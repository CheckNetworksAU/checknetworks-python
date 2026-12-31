from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_ticket_complaint_proposal_body_method import check_post_ticket_complaint_proposal_body_method
from ..models.post_ticket_complaint_proposal_body_method import PostTicketComplaintProposalBodyMethod
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="PostTicketComplaintProposalBody")



@_attrs_define
class PostTicketComplaintProposalBody:
    """ 
        Attributes:
            resolution (str):  Example: A credit of $40 for the two days without service..
            method (PostTicketComplaintProposalBodyMethod): How you told your end user about it. Example: phone.
            reasons (None | str | Unset): Why you proposed it.
            respond_by (datetime.date | None | Unset): The day you asked them to answer by. Not before today. Example:
                2027-01-15.
     """

    resolution: str
    method: PostTicketComplaintProposalBodyMethod
    reasons: None | str | Unset = UNSET
    respond_by: datetime.date | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        resolution = self.resolution

        method: str = self.method

        reasons: None | str | Unset
        if isinstance(self.reasons, Unset):
            reasons = UNSET
        else:
            reasons = self.reasons

        respond_by: None | str | Unset
        if isinstance(self.respond_by, Unset):
            respond_by = UNSET
        elif isinstance(self.respond_by, datetime.date):
            respond_by = self.respond_by.isoformat()
        else:
            respond_by = self.respond_by


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "resolution": resolution,
            "method": method,
        })
        if reasons is not UNSET:
            field_dict["reasons"] = reasons
        if respond_by is not UNSET:
            field_dict["respondBy"] = respond_by

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        resolution = d.pop("resolution")

        method = check_post_ticket_complaint_proposal_body_method(d.pop("method"))




        def _parse_reasons(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reasons = _parse_reasons(d.pop("reasons", UNSET))


        def _parse_respond_by(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                respond_by_type_0 = datetime.date.fromisoformat(data)



                return respond_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        respond_by = _parse_respond_by(d.pop("respondBy", UNSET))


        post_ticket_complaint_proposal_body = cls(
            resolution=resolution,
            method=method,
            reasons=reasons,
            respond_by=respond_by,
        )


        post_ticket_complaint_proposal_body.additional_properties = d
        return post_ticket_complaint_proposal_body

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
