from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="UpdatePortBody")



@_attrs_define
class UpdatePortBody:
    """ 
        Attributes:
            test_from (datetime.datetime | None | Unset):  Example: 2026-01-13T09:00:00+10:00.
            preferred_cutover_on (datetime.date | Unset):  Example: 2026-01-14.
            cutover_asap (bool | Unset):
     """

    test_from: datetime.datetime | None | Unset = UNSET
    preferred_cutover_on: datetime.date | Unset = UNSET
    cutover_asap: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        test_from: None | str | Unset
        if isinstance(self.test_from, Unset):
            test_from = UNSET
        elif isinstance(self.test_from, datetime.datetime):
            test_from = self.test_from.isoformat()
        else:
            test_from = self.test_from

        preferred_cutover_on: str | Unset = UNSET
        if not isinstance(self.preferred_cutover_on, Unset):
            preferred_cutover_on = self.preferred_cutover_on.isoformat()

        cutover_asap = self.cutover_asap


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if test_from is not UNSET:
            field_dict["testFrom"] = test_from
        if preferred_cutover_on is not UNSET:
            field_dict["preferredCutoverOn"] = preferred_cutover_on
        if cutover_asap is not UNSET:
            field_dict["cutoverAsap"] = cutover_asap

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_test_from(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                test_from_type_0 = datetime.datetime.fromisoformat(data)



                return test_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        test_from = _parse_test_from(d.pop("testFrom", UNSET))


        _preferred_cutover_on = d.pop("preferredCutoverOn", UNSET)
        preferred_cutover_on: datetime.date | Unset
        if isinstance(_preferred_cutover_on,  Unset):
            preferred_cutover_on = UNSET
        else:
            preferred_cutover_on = datetime.date.fromisoformat(_preferred_cutover_on)




        cutover_asap = d.pop("cutoverAsap", UNSET)

        update_port_body = cls(
            test_from=test_from,
            preferred_cutover_on=preferred_cutover_on,
            cutover_asap=cutover_asap,
        )


        update_port_body.additional_properties = d
        return update_port_body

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
