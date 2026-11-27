from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.set_retail_default_markup_body_markups_by_type import SetRetailDefaultMarkupBodyMarkupsByType





T = TypeVar("T", bound="SetRetailDefaultMarkupBody")



@_attrs_define
class SetRetailDefaultMarkupBody:
    """ 
        Attributes:
            default_markup_pct (float | None | str | Unset): The markup, a percentage of what we charge you, as a number or
                a numeric string ("30.00"), from 0 to 9999. Null clears it. Example: 30.
            markups_by_type (SetRetailDefaultMarkupBodyMarkupsByType | Unset): Your markups by product type, the whole set.
                A type you leave
                out, or send as null, uses the default markup. Key each markup
                by the product's service category. Examples are `hosted_pbx`,
                `data_and_internet`, `payg_sip_channels`,
                `au_geographic_numbers`, `sms` and `au_mobile_calls`. Example: {'hosted_pbx': 40, 'data_and_internet': '25.00'}.
     """

    default_markup_pct: float | None | str | Unset = UNSET
    markups_by_type: SetRetailDefaultMarkupBodyMarkupsByType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.set_retail_default_markup_body_markups_by_type import SetRetailDefaultMarkupBodyMarkupsByType # noqa: PLC0415
        default_markup_pct: float | None | str | Unset
        if isinstance(self.default_markup_pct, Unset):
            default_markup_pct = UNSET
        else:
            default_markup_pct = self.default_markup_pct

        markups_by_type: dict[str, Any] | Unset = UNSET
        if not isinstance(self.markups_by_type, Unset):
            markups_by_type = self.markups_by_type.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if default_markup_pct is not UNSET:
            field_dict["defaultMarkupPct"] = default_markup_pct
        if markups_by_type is not UNSET:
            field_dict["markupsByType"] = markups_by_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.set_retail_default_markup_body_markups_by_type import SetRetailDefaultMarkupBodyMarkupsByType # noqa: PLC0415
        d = dict(src_dict)
        def _parse_default_markup_pct(data: object) -> float | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | str | Unset, data)

        default_markup_pct = _parse_default_markup_pct(d.pop("defaultMarkupPct", UNSET))


        _markups_by_type = d.pop("markupsByType", UNSET)
        markups_by_type: SetRetailDefaultMarkupBodyMarkupsByType | Unset
        if isinstance(_markups_by_type,  Unset):
            markups_by_type = UNSET
        else:
            markups_by_type = SetRetailDefaultMarkupBodyMarkupsByType.from_dict(_markups_by_type)




        set_retail_default_markup_body = cls(
            default_markup_pct=default_markup_pct,
            markups_by_type=markups_by_type,
        )


        set_retail_default_markup_body.additional_properties = d
        return set_retail_default_markup_body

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
