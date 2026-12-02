from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="WebhookPriceRiseEventDataChangesItemBandType0")



@_attrs_define
class WebhookPriceRiseEventDataChangesItemBandType0:
    """ The volume band the unit price rises in, when the product is priced in bands by quantity. Null for a price that does
    not depend on quantity.

        Attributes:
            from_ (int): The first quantity in the band. Example: 100000.
            to (int | None): The last quantity in the band. Null for a band with no upper end.
     """

    from_: int
    to: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from_ = self.from_

        to: int | None
        to = self.to


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "from": from_,
            "to": to,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        from_ = d.pop("from")

        def _parse_to(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        to = _parse_to(d.pop("to"))


        webhook_price_rise_event_data_changes_item_band_type_0 = cls(
            from_=from_,
            to=to,
        )


        webhook_price_rise_event_data_changes_item_band_type_0.additional_properties = d
        return webhook_price_rise_event_data_changes_item_band_type_0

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
