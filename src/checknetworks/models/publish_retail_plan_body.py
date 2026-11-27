from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="PublishRetailPlanBody")



@_attrs_define
class PublishRetailPlanBody:
    """ 
        Attributes:
            effective_from (datetime.date | None | Unset): The date the version prices calls from. It defaults to today when
                you leave it out or send null. Example: 2026-12-01.
            acknowledge_drift (bool | None | Unset): Publish although the draft prices below cost or below its floor.
                Default: False.
     """

    effective_from: datetime.date | None | Unset = UNSET
    acknowledge_drift: bool | None | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        effective_from: None | str | Unset
        if isinstance(self.effective_from, Unset):
            effective_from = UNSET
        elif isinstance(self.effective_from, datetime.date):
            effective_from = self.effective_from.isoformat()
        else:
            effective_from = self.effective_from

        acknowledge_drift: bool | None | Unset
        if isinstance(self.acknowledge_drift, Unset):
            acknowledge_drift = UNSET
        else:
            acknowledge_drift = self.acknowledge_drift


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if effective_from is not UNSET:
            field_dict["effectiveFrom"] = effective_from
        if acknowledge_drift is not UNSET:
            field_dict["acknowledgeDrift"] = acknowledge_drift

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_effective_from(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                effective_from_type_0 = datetime.date.fromisoformat(data)



                return effective_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        effective_from = _parse_effective_from(d.pop("effectiveFrom", UNSET))


        def _parse_acknowledge_drift(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        acknowledge_drift = _parse_acknowledge_drift(d.pop("acknowledgeDrift", UNSET))


        publish_retail_plan_body = cls(
            effective_from=effective_from,
            acknowledge_drift=acknowledge_drift,
        )


        publish_retail_plan_body.additional_properties = d
        return publish_retail_plan_body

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
