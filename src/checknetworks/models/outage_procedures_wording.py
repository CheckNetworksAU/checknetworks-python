from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.outage_procedures_wording_approval_type_0 import OutageProceduresWordingApprovalType0





T = TypeVar("T", bound="OutageProceduresWording")



@_attrs_define
class OutageProceduresWording:
    """ One version of your wording for our template, with its approval.

        Attributes:
            telling_people (None | str): How We Tell You About an Outage: how you tell end users and the public
                (s19(1)(a)).
            keeping_updated (None | str): What We Tell You: what you say about an outage, how often you send
                updates, and how you say service is back (s19(1)(a)).
            reaching_us (None | str): Reporting a Fault: how to report one, and reach you in an outage
                (s19(1)(b)).
            outage_complaint (None | str): Making an Outage Complaint: how to complain about an outage, and what
                you do about it. Null in wording saved before this section was added,
                which needs it before it can be published again.
            urgent_help (None | str): Staying Connected During an Outage: how someone who needs urgent help
                reaches you in real time (s19(1)(b)).
            approval (None | OutageProceduresWordingApprovalType0): Null until approved, and again after the wording
                changes.
     """

    telling_people: None | str
    keeping_updated: None | str
    reaching_us: None | str
    outage_complaint: None | str
    urgent_help: None | str
    approval: None | OutageProceduresWordingApprovalType0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.outage_procedures_wording_approval_type_0 import OutageProceduresWordingApprovalType0 # noqa: PLC0415
        telling_people: None | str
        telling_people = self.telling_people

        keeping_updated: None | str
        keeping_updated = self.keeping_updated

        reaching_us: None | str
        reaching_us = self.reaching_us

        outage_complaint: None | str
        outage_complaint = self.outage_complaint

        urgent_help: None | str
        urgent_help = self.urgent_help

        approval: dict[str, Any] | None
        if isinstance(self.approval, OutageProceduresWordingApprovalType0):
            approval = self.approval.to_dict()
        else:
            approval = self.approval


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "tellingPeople": telling_people,
            "keepingUpdated": keeping_updated,
            "reachingUs": reaching_us,
            "outageComplaint": outage_complaint,
            "urgentHelp": urgent_help,
            "approval": approval,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.outage_procedures_wording_approval_type_0 import OutageProceduresWordingApprovalType0 # noqa: PLC0415
        d = dict(src_dict)
        def _parse_telling_people(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        telling_people = _parse_telling_people(d.pop("tellingPeople"))


        def _parse_keeping_updated(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        keeping_updated = _parse_keeping_updated(d.pop("keepingUpdated"))


        def _parse_reaching_us(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reaching_us = _parse_reaching_us(d.pop("reachingUs"))


        def _parse_outage_complaint(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        outage_complaint = _parse_outage_complaint(d.pop("outageComplaint"))


        def _parse_urgent_help(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        urgent_help = _parse_urgent_help(d.pop("urgentHelp"))


        def _parse_approval(data: object) -> None | OutageProceduresWordingApprovalType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                approval_type_0 = OutageProceduresWordingApprovalType0.from_dict(data)



                return approval_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OutageProceduresWordingApprovalType0, data)

        approval = _parse_approval(d.pop("approval"))


        outage_procedures_wording = cls(
            telling_people=telling_people,
            keeping_updated=keeping_updated,
            reaching_us=reaching_us,
            outage_complaint=outage_complaint,
            urgent_help=urgent_help,
            approval=approval,
        )


        outage_procedures_wording.additional_properties = d
        return outage_procedures_wording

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
