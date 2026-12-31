from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.authority_copy_request_status import AuthorityCopyRequestStatus
from ..models.authority_copy_request_status import check_authority_copy_request_status
from typing import cast
import datetime






T = TypeVar("T", bound="AuthorityCopyRequest")



@_attrs_define
class AuthorityCopyRequest:
    """ A request from the end user's previous provider for a copy of the customer authority behind a transfer or a port,
    and the copy you uploaded. The file itself is kept privately with us and never served back.

        Attributes:
            status (AuthorityCopyRequestStatus): Where the request stands:

                - `requested`: we are waiting for your copy.
                - `overdue`: `dueAt` has passed and we have no copy. Upload it now.
                - `uploaded`: we have your copy and are passing it on.
                - `passedOn`: we sent it to the previous provider. The request is closed.
            requested_at (datetime.datetime): When the previous provider asked us.
            due_at (datetime.datetime): When they must have it, two business days after they asked.
            file_name (None | str): The name of the file you uploaded, or null. Example: authority-jane-citizen.pdf.
            uploaded_at (datetime.datetime | None): When you uploaded it, or null.
            passed_on_at (datetime.datetime | None): When we passed it on, or null.
     """

    status: AuthorityCopyRequestStatus
    requested_at: datetime.datetime
    due_at: datetime.datetime
    file_name: None | str
    uploaded_at: datetime.datetime | None
    passed_on_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        status: str = self.status

        requested_at = self.requested_at.isoformat()

        due_at = self.due_at.isoformat()

        file_name: None | str
        file_name = self.file_name

        uploaded_at: None | str
        if isinstance(self.uploaded_at, datetime.datetime):
            uploaded_at = self.uploaded_at.isoformat()
        else:
            uploaded_at = self.uploaded_at

        passed_on_at: None | str
        if isinstance(self.passed_on_at, datetime.datetime):
            passed_on_at = self.passed_on_at.isoformat()
        else:
            passed_on_at = self.passed_on_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
            "requestedAt": requested_at,
            "dueAt": due_at,
            "fileName": file_name,
            "uploadedAt": uploaded_at,
            "passedOnAt": passed_on_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = check_authority_copy_request_status(d.pop("status"))




        requested_at = datetime.datetime.fromisoformat(d.pop("requestedAt"))




        due_at = datetime.datetime.fromisoformat(d.pop("dueAt"))




        def _parse_file_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        file_name = _parse_file_name(d.pop("fileName"))


        def _parse_uploaded_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                uploaded_at_type_0 = datetime.datetime.fromisoformat(data)



                return uploaded_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        uploaded_at = _parse_uploaded_at(d.pop("uploadedAt"))


        def _parse_passed_on_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                passed_on_at_type_0 = datetime.datetime.fromisoformat(data)



                return passed_on_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        passed_on_at = _parse_passed_on_at(d.pop("passedOnAt"))


        authority_copy_request = cls(
            status=status,
            requested_at=requested_at,
            due_at=due_at,
            file_name=file_name,
            uploaded_at=uploaded_at,
            passed_on_at=passed_on_at,
        )


        authority_copy_request.additional_properties = d
        return authority_copy_request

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
