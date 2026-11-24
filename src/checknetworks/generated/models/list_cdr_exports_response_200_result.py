from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.cdr_export import CdrExport
  from ..models.list_cdr_exports_response_200_result_sftp_login import ListCdrExportsResponse200ResultSftpLogin





T = TypeVar("T", bound="ListCdrExportsResponse200Result")



@_attrs_define
class ListCdrExportsResponse200Result:
    """ 
        Attributes:
            exports (list[CdrExport] | Unset):
            sftp_login (ListCdrExportsResponse200ResultSftpLogin | Unset):
     """

    exports: list[CdrExport] | Unset = UNSET
    sftp_login: ListCdrExportsResponse200ResultSftpLogin | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.cdr_export import CdrExport # noqa: PLC0415
        from ..models.list_cdr_exports_response_200_result_sftp_login import ListCdrExportsResponse200ResultSftpLogin # noqa: PLC0415
        exports: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.exports, Unset):
            exports = []
            for exports_item_data in self.exports:
                exports_item = exports_item_data.to_dict()
                exports.append(exports_item)



        sftp_login: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sftp_login, Unset):
            sftp_login = self.sftp_login.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if exports is not UNSET:
            field_dict["exports"] = exports
        if sftp_login is not UNSET:
            field_dict["sftpLogin"] = sftp_login

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cdr_export import CdrExport # noqa: PLC0415
        from ..models.list_cdr_exports_response_200_result_sftp_login import ListCdrExportsResponse200ResultSftpLogin # noqa: PLC0415
        d = dict(src_dict)
        _exports = d.pop("exports", UNSET)
        exports: list[CdrExport] | Unset = UNSET
        if _exports is not UNSET:
            exports = []
            for exports_item_data in _exports:
                exports_item = CdrExport.from_dict(exports_item_data)



                exports.append(exports_item)


        _sftp_login = d.pop("sftpLogin", UNSET)
        sftp_login: ListCdrExportsResponse200ResultSftpLogin | Unset
        if isinstance(_sftp_login,  Unset):
            sftp_login = UNSET
        else:
            sftp_login = ListCdrExportsResponse200ResultSftpLogin.from_dict(_sftp_login)




        list_cdr_exports_response_200_result = cls(
            exports=exports,
            sftp_login=sftp_login,
        )


        list_cdr_exports_response_200_result.additional_properties = d
        return list_cdr_exports_response_200_result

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
