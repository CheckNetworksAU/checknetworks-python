from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.res_line_resolution import ResLineResolution





T = TypeVar("T", bound="CancelNumberBody")



@_attrs_define
class CancelNumberBody:
    """ 
        Attributes:
            res_line_resolutions (list[ResLineResolution] | Unset): One choice for each Res Line the release would leave
                with no number, as a `409` `res_line_needs_number` names them.
     """

    res_line_resolutions: list[ResLineResolution] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.res_line_resolution import ResLineResolution # noqa: PLC0415
        res_line_resolutions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.res_line_resolutions, Unset):
            res_line_resolutions = []
            for res_line_resolutions_item_data in self.res_line_resolutions:
                res_line_resolutions_item = res_line_resolutions_item_data.to_dict()
                res_line_resolutions.append(res_line_resolutions_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if res_line_resolutions is not UNSET:
            field_dict["resLineResolutions"] = res_line_resolutions

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.res_line_resolution import ResLineResolution # noqa: PLC0415
        d = dict(src_dict)
        _res_line_resolutions = d.pop("resLineResolutions", UNSET)
        res_line_resolutions: list[ResLineResolution] | Unset = UNSET
        if _res_line_resolutions is not UNSET:
            res_line_resolutions = []
            for res_line_resolutions_item_data in _res_line_resolutions:
                res_line_resolutions_item = ResLineResolution.from_dict(res_line_resolutions_item_data)



                res_line_resolutions.append(res_line_resolutions_item)


        cancel_number_body = cls(
            res_line_resolutions=res_line_resolutions,
        )


        cancel_number_body.additional_properties = d
        return cancel_number_body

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
