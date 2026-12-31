from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PutComplianceOutageProceduresBody")



@_attrs_define
class PutComplianceOutageProceduresBody:
    """ 
        Attributes:
            telling_people (None | str | Unset):
            keeping_updated (None | str | Unset):
            reaching_us (None | str | Unset):
            outage_complaint (None | str | Unset):
            urgent_help (None | str | Unset):
     """

    telling_people: None | str | Unset = UNSET
    keeping_updated: None | str | Unset = UNSET
    reaching_us: None | str | Unset = UNSET
    outage_complaint: None | str | Unset = UNSET
    urgent_help: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        telling_people: None | str | Unset
        if isinstance(self.telling_people, Unset):
            telling_people = UNSET
        else:
            telling_people = self.telling_people

        keeping_updated: None | str | Unset
        if isinstance(self.keeping_updated, Unset):
            keeping_updated = UNSET
        else:
            keeping_updated = self.keeping_updated

        reaching_us: None | str | Unset
        if isinstance(self.reaching_us, Unset):
            reaching_us = UNSET
        else:
            reaching_us = self.reaching_us

        outage_complaint: None | str | Unset
        if isinstance(self.outage_complaint, Unset):
            outage_complaint = UNSET
        else:
            outage_complaint = self.outage_complaint

        urgent_help: None | str | Unset
        if isinstance(self.urgent_help, Unset):
            urgent_help = UNSET
        else:
            urgent_help = self.urgent_help


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if telling_people is not UNSET:
            field_dict["tellingPeople"] = telling_people
        if keeping_updated is not UNSET:
            field_dict["keepingUpdated"] = keeping_updated
        if reaching_us is not UNSET:
            field_dict["reachingUs"] = reaching_us
        if outage_complaint is not UNSET:
            field_dict["outageComplaint"] = outage_complaint
        if urgent_help is not UNSET:
            field_dict["urgentHelp"] = urgent_help

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_telling_people(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        telling_people = _parse_telling_people(d.pop("tellingPeople", UNSET))


        def _parse_keeping_updated(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        keeping_updated = _parse_keeping_updated(d.pop("keepingUpdated", UNSET))


        def _parse_reaching_us(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reaching_us = _parse_reaching_us(d.pop("reachingUs", UNSET))


        def _parse_outage_complaint(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        outage_complaint = _parse_outage_complaint(d.pop("outageComplaint", UNSET))


        def _parse_urgent_help(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        urgent_help = _parse_urgent_help(d.pop("urgentHelp", UNSET))


        put_compliance_outage_procedures_body = cls(
            telling_people=telling_people,
            keeping_updated=keeping_updated,
            reaching_us=reaching_us,
            outage_complaint=outage_complaint,
            urgent_help=urgent_help,
        )


        put_compliance_outage_procedures_body.additional_properties = d
        return put_compliance_outage_procedures_body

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
