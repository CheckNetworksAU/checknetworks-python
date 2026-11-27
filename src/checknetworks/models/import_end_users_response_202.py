from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.end_user_import import EndUserImport





T = TypeVar("T", bound="ImportEndUsersResponse202")



@_attrs_define
class ImportEndUsersResponse202:
    """ 
        Attributes:
            result (EndUserImport | Unset): One end-user import, as the portal's Import page lists it. The counts are
                null while it is `processing`. A `failed` import stopped part-way: its
                counts are of the rows it wrote, and the rest of the `total` were not run.
     """

    result: EndUserImport | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.end_user_import import EndUserImport # noqa: PLC0415
        result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if result is not UNSET:
            field_dict["result"] = result

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.end_user_import import EndUserImport # noqa: PLC0415
        d = dict(src_dict)
        _result = d.pop("result", UNSET)
        result: EndUserImport | Unset
        if isinstance(_result,  Unset):
            result = UNSET
        else:
            result = EndUserImport.from_dict(_result)




        import_end_users_response_202 = cls(
            result=result,
        )


        import_end_users_response_202.additional_properties = d
        return import_end_users_response_202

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
