from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.outage_procedures_live_type_0_approval_type_0 import OutageProceduresLiveType0ApprovalType0





T = TypeVar("T", bound="OutageProceduresLiveType0")



@_attrs_define
class OutageProceduresLiveType0:
    """ The wording your end users see now. Null unless `source` is
    `template`. `wording` is your latest, kept whatever is published.

        Attributes:
            telling_people (None | str):
            keeping_updated (None | str):
            reaching_us (None | str):
            outage_complaint (None | str): Null when the wording was published before this section was added.
                Your end users still read it under its four earlier headings.
            urgent_help (None | str):
            approval (None | OutageProceduresLiveType0ApprovalType0):
     """

    telling_people: None | str
    keeping_updated: None | str
    reaching_us: None | str
    outage_complaint: None | str
    urgent_help: None | str
    approval: None | OutageProceduresLiveType0ApprovalType0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.outage_procedures_live_type_0_approval_type_0 import OutageProceduresLiveType0ApprovalType0 # noqa: PLC0415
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
        if isinstance(self.approval, OutageProceduresLiveType0ApprovalType0):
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
        from ..models.outage_procedures_live_type_0_approval_type_0 import OutageProceduresLiveType0ApprovalType0 # noqa: PLC0415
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


        def _parse_approval(data: object) -> None | OutageProceduresLiveType0ApprovalType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                approval_type_0 = OutageProceduresLiveType0ApprovalType0.from_dict(data)



                return approval_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OutageProceduresLiveType0ApprovalType0, data)

        approval = _parse_approval(d.pop("approval"))


        outage_procedures_live_type_0 = cls(
            telling_people=telling_people,
            keeping_updated=keeping_updated,
            reaching_us=reaching_us,
            outage_complaint=outage_complaint,
            urgent_help=urgent_help,
            approval=approval,
        )


        outage_procedures_live_type_0.additional_properties = d
        return outage_procedures_live_type_0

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
