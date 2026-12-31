from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.outage_procedures import OutageProcedures





T = TypeVar("T", bound="PutComplianceOutageProceduresFileResponse200")



@_attrs_define
class PutComplianceOutageProceduresFileResponse200:
    """ 
        Attributes:
            result (OutageProcedures): Your outage procedures, under the Customer Communications for Outages
                Industry Standard 2024 (s19): how you tell end users and the public about
                an outage, and help people who need it urgently. Your end-user portal links
                to what you publish. It stays open while you have none published.

                You publish them one of three ways: your wording in our template, a PDF or
                a link. A PDF or a link is published as you send it. The template's wording
                is approved by a named person and published in the portal, at `portalUrl`.

                All three need a support phone number in your portal branding first
                (`supportPhone` on `/end-user-portal/branding`). What you have already
                published stays up without one.
     """

    result: OutageProcedures
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.outage_procedures import OutageProcedures # noqa: PLC0415
        result = self.result.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "result": result,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.outage_procedures import OutageProcedures # noqa: PLC0415
        d = dict(src_dict)
        result = OutageProcedures.from_dict(d.pop("result"))




        put_compliance_outage_procedures_file_response_200 = cls(
            result=result,
        )


        put_compliance_outage_procedures_file_response_200.additional_properties = d
        return put_compliance_outage_procedures_file_response_200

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
