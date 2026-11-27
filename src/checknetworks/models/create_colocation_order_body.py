from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.colocation_sell_unit import check_colocation_sell_unit
from ..models.colocation_sell_unit import ColocationSellUnit
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CreateColocationOrderBody")



@_attrs_define
class CreateColocationOrderBody:
    """ 
        Attributes:
            site_id (str): The site's code, from `GET /colocation/sites`. Example: SYD1.
            sell_unit (ColocationSellUnit): The tier: a full rack, a half rack, or 1, 2, 4 or 10 rack units. Full and half
                racks are priced by quote. Example: ru2.
            requested_power_amps (int | None | Unset): The power you need, in amps, when more than the tier includes.
            notes (None | str | Unset):
     """

    site_id: str
    sell_unit: ColocationSellUnit
    requested_power_amps: int | None | Unset = UNSET
    notes: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        site_id = self.site_id

        sell_unit: str = self.sell_unit

        requested_power_amps: int | None | Unset
        if isinstance(self.requested_power_amps, Unset):
            requested_power_amps = UNSET
        else:
            requested_power_amps = self.requested_power_amps

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "siteId": site_id,
            "sellUnit": sell_unit,
        })
        if requested_power_amps is not UNSET:
            field_dict["requestedPowerAmps"] = requested_power_amps
        if notes is not UNSET:
            field_dict["notes"] = notes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        site_id = d.pop("siteId")

        sell_unit = check_colocation_sell_unit(d.pop("sellUnit"))




        def _parse_requested_power_amps(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        requested_power_amps = _parse_requested_power_amps(d.pop("requestedPowerAmps", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        create_colocation_order_body = cls(
            site_id=site_id,
            sell_unit=sell_unit,
            requested_power_amps=requested_power_amps,
            notes=notes,
        )


        create_colocation_order_body.additional_properties = d
        return create_colocation_order_body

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
