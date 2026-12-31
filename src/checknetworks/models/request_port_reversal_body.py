from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..models.request_port_reversal_body_reason import check_request_port_reversal_body_reason
from ..models.request_port_reversal_body_reason import RequestPortReversalBodyReason
from ..types import File, FileTypes
from ..types import UNSET, Unset
from io import BytesIO
from typing import cast
import datetime






T = TypeVar("T", bound="RequestPortReversalBody")



@_attrs_define
class RequestPortReversalBody:
    """ 
        Attributes:
            reason (RequestPortReversalBodyReason): Why the port is being reversed:

                - `notAuthorised`: the customer did not authorise the port. The
                  only reason a mobile port takes.
                - `customerCancelled`: the customer cancelled within their
                  cooling-off rights. A port-in only.
                - `portedInError`: the wrong number was ported.
            authorised_on (datetime.date): The day the customer authorised the reversal, on or after the day the port
                completed.
            file (File): The customer's authorisation of the reversal, a PDF, JPEG or PNG up to 10 MB.
            details (str | Unset): Anything else our team should know.
     """

    reason: RequestPortReversalBodyReason
    authorised_on: datetime.date
    file: File
    details: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        reason: str = self.reason

        authorised_on = self.authorised_on.isoformat()

        file = self.file.to_tuple()


        details = self.details


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "reason": reason,
            "authorisedOn": authorised_on,
            "file": file,
        })
        if details is not UNSET:
            field_dict["details"] = details

        return field_dict


    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("reason", (None, str(self.reason).encode(), "text/plain")))



        files.append(("authorisedOn", (None, self.authorised_on.isoformat().encode(), "text/plain")))



        files.append(("file", self.file.to_tuple()))



        if not isinstance(self.details, Unset):
            files.append(("details", (None, str(self.details).encode(), "text/plain")))




        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))



        return files


    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reason = check_request_port_reversal_body_reason(d.pop("reason"))




        authorised_on = datetime.date.fromisoformat(d.pop("authorisedOn"))




        file = File(
             payload = BytesIO(d.pop("file"))
        )




        details = d.pop("details", UNSET)

        request_port_reversal_body = cls(
            reason=reason,
            authorised_on=authorised_on,
            file=file,
            details=details,
        )


        request_port_reversal_body.additional_properties = d
        return request_port_reversal_body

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
