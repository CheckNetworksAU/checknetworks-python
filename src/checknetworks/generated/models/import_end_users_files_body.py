from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..types import File, FileTypes
from ..types import UNSET, Unset
from io import BytesIO






T = TypeVar("T", bound="ImportEndUsersFilesBody")



@_attrs_define
class ImportEndUsersFilesBody:
    """ 
        Attributes:
            file (File): The CSV file, as the portal takes it. Up to 10 MB.
            validate_only (bool | Unset):
            send_welcome (bool | Unset):  Default: True.
     """

    file: File
    validate_only: bool | Unset = UNSET
    send_welcome: bool | Unset = True
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        file = self.file.to_tuple()


        validate_only = self.validate_only

        send_welcome = self.send_welcome


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "file": file,
        })
        if validate_only is not UNSET:
            field_dict["validateOnly"] = validate_only
        if send_welcome is not UNSET:
            field_dict["sendWelcome"] = send_welcome

        return field_dict


    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("file", self.file.to_tuple()))



        if not isinstance(self.validate_only, Unset):
            files.append(("validateOnly", (None, str(self.validate_only).encode(), "text/plain")))



        if not isinstance(self.send_welcome, Unset):
            files.append(("sendWelcome", (None, str(self.send_welcome).encode(), "text/plain")))




        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))



        return files


    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        file = File(
             payload = BytesIO(d.pop("file"))
        )




        validate_only = d.pop("validateOnly", UNSET)

        send_welcome = d.pop("sendWelcome", UNSET)

        import_end_users_files_body = cls(
            file=file,
            validate_only=validate_only,
            send_welcome=send_welcome,
        )


        import_end_users_files_body.additional_properties = d
        return import_end_users_files_body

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
