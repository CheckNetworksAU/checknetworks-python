from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CreateComplaintAssistanceBody")



@_attrs_define
class CreateComplaintAssistanceBody:
    """ 
        Attributes:
            key_issues (str): What the complaint is about. Example: No internet at the premises since 6 am on 4 January..
            their_deadlines (str): Each date you must meet for your end user. Example: Propose a resolution by 19 January
                2027..
            complaint (None | str | Unset): The `reference` of the end user's complaint. It must be open. Example:
                INC-4H8M2P.
            network_outage (bool | Unset): Whether it is a network outage complaint, or may be one. Required without
                `complaint`. A `complaint` that is already one counts whatever you send.
            assessed_cause (None | str | Unset): What you think caused it and how it could be fixed, where you can tell.
            assistance_wanted (None | str | Unset): What you would like us to do.
     """

    key_issues: str
    their_deadlines: str
    complaint: None | str | Unset = UNSET
    network_outage: bool | Unset = UNSET
    assessed_cause: None | str | Unset = UNSET
    assistance_wanted: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        key_issues = self.key_issues

        their_deadlines = self.their_deadlines

        complaint: None | str | Unset
        if isinstance(self.complaint, Unset):
            complaint = UNSET
        else:
            complaint = self.complaint

        network_outage = self.network_outage

        assessed_cause: None | str | Unset
        if isinstance(self.assessed_cause, Unset):
            assessed_cause = UNSET
        else:
            assessed_cause = self.assessed_cause

        assistance_wanted: None | str | Unset
        if isinstance(self.assistance_wanted, Unset):
            assistance_wanted = UNSET
        else:
            assistance_wanted = self.assistance_wanted


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "keyIssues": key_issues,
            "theirDeadlines": their_deadlines,
        })
        if complaint is not UNSET:
            field_dict["complaint"] = complaint
        if network_outage is not UNSET:
            field_dict["networkOutage"] = network_outage
        if assessed_cause is not UNSET:
            field_dict["assessedCause"] = assessed_cause
        if assistance_wanted is not UNSET:
            field_dict["assistanceWanted"] = assistance_wanted

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key_issues = d.pop("keyIssues")

        their_deadlines = d.pop("theirDeadlines")

        def _parse_complaint(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        complaint = _parse_complaint(d.pop("complaint", UNSET))


        network_outage = d.pop("networkOutage", UNSET)

        def _parse_assessed_cause(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        assessed_cause = _parse_assessed_cause(d.pop("assessedCause", UNSET))


        def _parse_assistance_wanted(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        assistance_wanted = _parse_assistance_wanted(d.pop("assistanceWanted", UNSET))


        create_complaint_assistance_body = cls(
            key_issues=key_issues,
            their_deadlines=their_deadlines,
            complaint=complaint,
            network_outage=network_outage,
            assessed_cause=assessed_cause,
            assistance_wanted=assistance_wanted,
        )


        create_complaint_assistance_body.additional_properties = d
        return create_complaint_assistance_body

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
