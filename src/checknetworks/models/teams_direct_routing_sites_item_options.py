from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="TeamsDirectRoutingSitesItemOptions")



@_attrs_define
class TeamsDirectRoutingSitesItemOptions:
    """ Whether this site's SBC reaches Microsoft. We send Microsoft a SIP OPTIONS ping from each site every minute.

        Attributes:
            ok (bool | None): True when the last ping was answered. Null when we cannot tell just now.
            last_ok_at (datetime.datetime | None | Unset): When the last ping was answered.
            last_failure_at (datetime.datetime | None | Unset): When the last ping failed.
            last_failure_code (int | None | Unset): The SIP response code of the last failed ping. Null when none has
                failed. Example: 503.
     """

    ok: bool | None
    last_ok_at: datetime.datetime | None | Unset = UNSET
    last_failure_at: datetime.datetime | None | Unset = UNSET
    last_failure_code: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        ok: bool | None
        ok = self.ok

        last_ok_at: None | str | Unset
        if isinstance(self.last_ok_at, Unset):
            last_ok_at = UNSET
        elif isinstance(self.last_ok_at, datetime.datetime):
            last_ok_at = self.last_ok_at.isoformat()
        else:
            last_ok_at = self.last_ok_at

        last_failure_at: None | str | Unset
        if isinstance(self.last_failure_at, Unset):
            last_failure_at = UNSET
        elif isinstance(self.last_failure_at, datetime.datetime):
            last_failure_at = self.last_failure_at.isoformat()
        else:
            last_failure_at = self.last_failure_at

        last_failure_code: int | None | Unset
        if isinstance(self.last_failure_code, Unset):
            last_failure_code = UNSET
        else:
            last_failure_code = self.last_failure_code


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "ok": ok,
        })
        if last_ok_at is not UNSET:
            field_dict["lastOkAt"] = last_ok_at
        if last_failure_at is not UNSET:
            field_dict["lastFailureAt"] = last_failure_at
        if last_failure_code is not UNSET:
            field_dict["lastFailureCode"] = last_failure_code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_ok(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        ok = _parse_ok(d.pop("ok"))


        def _parse_last_ok_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_ok_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_ok_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_ok_at = _parse_last_ok_at(d.pop("lastOkAt", UNSET))


        def _parse_last_failure_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_failure_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_failure_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_failure_at = _parse_last_failure_at(d.pop("lastFailureAt", UNSET))


        def _parse_last_failure_code(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        last_failure_code = _parse_last_failure_code(d.pop("lastFailureCode", UNSET))


        teams_direct_routing_sites_item_options = cls(
            ok=ok,
            last_ok_at=last_ok_at,
            last_failure_at=last_failure_at,
            last_failure_code=last_failure_code,
        )


        teams_direct_routing_sites_item_options.additional_properties = d
        return teams_direct_routing_sites_item_options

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
