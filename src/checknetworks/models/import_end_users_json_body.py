from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.import_end_users_json_body_rows_item import ImportEndUsersJsonBodyRowsItem





T = TypeVar("T", bound="ImportEndUsersJsonBody")



@_attrs_define
class ImportEndUsersJsonBody:
    """ 
        Attributes:
            rows (list[ImportEndUsersJsonBodyRowsItem]):
            validate_only (bool | Unset):
            send_welcome (bool | Unset):  Default: True.
     """

    rows: list[ImportEndUsersJsonBodyRowsItem]
    validate_only: bool | Unset = UNSET
    send_welcome: bool | Unset = True
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.import_end_users_json_body_rows_item import ImportEndUsersJsonBodyRowsItem # noqa: PLC0415
        rows = []
        for rows_item_data in self.rows:
            rows_item = rows_item_data.to_dict()
            rows.append(rows_item)



        validate_only = self.validate_only

        send_welcome = self.send_welcome


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "rows": rows,
        })
        if validate_only is not UNSET:
            field_dict["validateOnly"] = validate_only
        if send_welcome is not UNSET:
            field_dict["sendWelcome"] = send_welcome

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.import_end_users_json_body_rows_item import ImportEndUsersJsonBodyRowsItem # noqa: PLC0415
        d = dict(src_dict)
        rows = []
        _rows = d.pop("rows")
        for rows_item_data in (_rows):
            rows_item = ImportEndUsersJsonBodyRowsItem.from_dict(rows_item_data)



            rows.append(rows_item)


        validate_only = d.pop("validateOnly", UNSET)

        send_welcome = d.pop("sendWelcome", UNSET)

        import_end_users_json_body = cls(
            rows=rows,
            validate_only=validate_only,
            send_welcome=send_welcome,
        )


        import_end_users_json_body.additional_properties = d
        return import_end_users_json_body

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
