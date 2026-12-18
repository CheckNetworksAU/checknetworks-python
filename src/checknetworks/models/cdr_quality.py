from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.cdr_quality_side import CdrQualitySide





T = TypeVar("T", bound="CdrQuality")



@_attrs_define
class CdrQuality:
    """ The call's media quality, as each side heard it. It, `codec` and `poorQuality` are in the JSON only: no CSV carries
    them. `callerHeard` is what the party that made the call heard. `answererHeard` is what the side that answered
    heard. Each figure is null when the call has none, for example an unanswered call, or a side that sent no RTCP
    reports.

        Attributes:
            caller_heard (CdrQualitySide): One side's media quality on a call.
            answerer_heard (CdrQualitySide): One side's media quality on a call.
     """

    caller_heard: CdrQualitySide
    answerer_heard: CdrQualitySide
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.cdr_quality_side import CdrQualitySide # noqa: PLC0415
        caller_heard = self.caller_heard.to_dict()

        answerer_heard = self.answerer_heard.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "callerHeard": caller_heard,
            "answererHeard": answerer_heard,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cdr_quality_side import CdrQualitySide # noqa: PLC0415
        d = dict(src_dict)
        caller_heard = CdrQualitySide.from_dict(d.pop("callerHeard"))




        answerer_heard = CdrQualitySide.from_dict(d.pop("answererHeard"))




        cdr_quality = cls(
            caller_heard=caller_heard,
            answerer_heard=answerer_heard,
        )


        cdr_quality.additional_properties = d
        return cdr_quality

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
