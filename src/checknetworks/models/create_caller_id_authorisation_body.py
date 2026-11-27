from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..types import File, FileTypes
from io import BytesIO






T = TypeVar("T", bound="CreateCallerIdAuthorisationBody")



@_attrs_define
class CreateCallerIdAuthorisationBody:
    """ 
        Attributes:
            number (str):  Example: 0299990000.
            reason (str): Why you need to present this number.
            evidence (File): Proof you may use the number. PDF, PNG or JPEG, up to 8 MB.
     """

    number: str
    reason: str
    evidence: File
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        number = self.number

        reason = self.reason

        evidence = self.evidence.to_tuple()



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "number": number,
            "reason": reason,
            "evidence": evidence,
        })

        return field_dict


    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("number", (None, str(self.number).encode(), "text/plain")))



        files.append(("reason", (None, str(self.reason).encode(), "text/plain")))



        files.append(("evidence", self.evidence.to_tuple()))




        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))



        return files


    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        number = d.pop("number")

        reason = d.pop("reason")

        evidence = File(
             payload = BytesIO(d.pop("evidence"))
        )




        create_caller_id_authorisation_body = cls(
            number=number,
            reason=reason,
            evidence=evidence,
        )


        create_caller_id_authorisation_body.additional_properties = d
        return create_caller_id_authorisation_body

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
