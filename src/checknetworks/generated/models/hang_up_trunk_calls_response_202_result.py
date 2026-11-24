from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="HangUpTrunkCallsResponse202Result")



@_attrs_define
class HangUpTrunkCallsResponse202Result:
    """ 
        Attributes:
            trunk (str): The trunk as `GET /trunks` names it (its SIP username, else its `id`). Example: 784512.
            ended (int): Calls hung up. Example: 2.
            skipped (int): Emergency calls (000, 112, 106), left up. Example: 1.
            failed (int): Calls the network could not end. Example: 0.
     """

    trunk: str
    ended: int
    skipped: int
    failed: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        trunk = self.trunk

        ended = self.ended

        skipped = self.skipped

        failed = self.failed


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "trunk": trunk,
            "ended": ended,
            "skipped": skipped,
            "failed": failed,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        trunk = d.pop("trunk")

        ended = d.pop("ended")

        skipped = d.pop("skipped")

        failed = d.pop("failed")

        hang_up_trunk_calls_response_202_result = cls(
            trunk=trunk,
            ended=ended,
            skipped=skipped,
            failed=failed,
        )


        hang_up_trunk_calls_response_202_result.additional_properties = d
        return hang_up_trunk_calls_response_202_result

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
