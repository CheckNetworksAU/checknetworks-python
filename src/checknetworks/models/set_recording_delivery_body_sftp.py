from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="SetRecordingDeliveryBodySftp")



@_attrs_define
class SetRecordingDeliveryBodySftp:
    """ Required when `kind` is `sftp`.

        Attributes:
            host (str | Unset):
            port (int | Unset):
            username (str | Unset): Letters, digits, dots, dashes and underscores, starting with a letter, digit or
                underscore.
            path (None | str | Unset): The folder, relative to the user's home unless it starts with `/`.
            private_key (str | Unset):
     """

    host: str | Unset = UNSET
    port: int | Unset = UNSET
    username: str | Unset = UNSET
    path: None | str | Unset = UNSET
    private_key: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        host = self.host

        port = self.port

        username = self.username

        path: None | str | Unset
        if isinstance(self.path, Unset):
            path = UNSET
        else:
            path = self.path

        private_key = self.private_key


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if host is not UNSET:
            field_dict["host"] = host
        if port is not UNSET:
            field_dict["port"] = port
        if username is not UNSET:
            field_dict["username"] = username
        if path is not UNSET:
            field_dict["path"] = path
        if private_key is not UNSET:
            field_dict["privateKey"] = private_key

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        host = d.pop("host", UNSET)

        port = d.pop("port", UNSET)

        username = d.pop("username", UNSET)

        def _parse_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        path = _parse_path(d.pop("path", UNSET))


        private_key = d.pop("privateKey", UNSET)

        set_recording_delivery_body_sftp = cls(
            host=host,
            port=port,
            username=username,
            path=path,
            private_key=private_key,
        )


        set_recording_delivery_body_sftp.additional_properties = d
        return set_recording_delivery_body_sftp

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
