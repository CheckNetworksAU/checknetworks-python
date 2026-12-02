from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.interconnect_tag_check_reason_type_1 import check_interconnect_tag_check_reason_type_1
from ..models.interconnect_tag_check_reason_type_1 import InterconnectTagCheckReasonType1
from ..models.interconnect_tag_check_reason_type_2_type_1 import check_interconnect_tag_check_reason_type_2_type_1
from ..models.interconnect_tag_check_reason_type_2_type_1 import InterconnectTagCheckReasonType2Type1
from ..models.interconnect_tag_check_reason_type_3_type_1 import check_interconnect_tag_check_reason_type_3_type_1
from ..models.interconnect_tag_check_reason_type_3_type_1 import InterconnectTagCheckReasonType3Type1
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.interconnect_tag_check_reserved_for_type_0 import InterconnectTagCheckReservedForType0
  from ..models.interconnect_tag_check_warnings_item import InterconnectTagCheckWarningsItem
  from ..models.interconnect_tag_holder import InterconnectTagHolder





T = TypeVar("T", bound="InterconnectTagCheck")



@_attrs_define
class InterconnectTagCheck:
    """ Whether a tag can be used on your interconnect. It is the same check we make when you provision a layer 2 order with
    a `cTag` and when a private network site takes a tag on the port, so the answer here is the answer you get then.

        Attributes:
            tag (int): The tag checked.
            available (bool): Whether the tag can be used. False when `reason` is set.
            warnings (list[InterconnectTagCheckWarningsItem]): One for each of your pending orders that has already chosen
                this tag on the port. The tag is still available: the service built first keeps it, and the other is refused
                when it is built.
            reason (InterconnectTagCheckReasonType1 | InterconnectTagCheckReasonType2Type1 |
                InterconnectTagCheckReasonType3Type1 | None | Unset): Why the tag is refused: `outOfRange` outside 2 to 4094,
                `reserved` when it is a POI's tag on the port, `inUse` when a service or a private network site holds it. Null
                when it is available.
            message (None | str | Unset): The reason as a sentence, naming what holds the tag. Null when it is available.
            reserved_for (InterconnectTagCheckReservedForType0 | None | Unset): The POI the tag is reserved for, when
                `reason` is `reserved`.
            held_by (InterconnectTagHolder | None | Unset): What holds the tag, when `reason` is `inUse`.
     """

    tag: int
    available: bool
    warnings: list[InterconnectTagCheckWarningsItem]
    reason: InterconnectTagCheckReasonType1 | InterconnectTagCheckReasonType2Type1 | InterconnectTagCheckReasonType3Type1 | None | Unset = UNSET
    message: None | str | Unset = UNSET
    reserved_for: InterconnectTagCheckReservedForType0 | None | Unset = UNSET
    held_by: InterconnectTagHolder | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.interconnect_tag_check_reserved_for_type_0 import InterconnectTagCheckReservedForType0 # noqa: PLC0415
        from ..models.interconnect_tag_check_warnings_item import InterconnectTagCheckWarningsItem # noqa: PLC0415
        from ..models.interconnect_tag_holder import InterconnectTagHolder # noqa: PLC0415
        tag = self.tag

        available = self.available

        warnings = []
        for warnings_item_data in self.warnings:
            warnings_item = warnings_item_data.to_dict()
            warnings.append(warnings_item)



        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        elif isinstance(self.reason, str):
            reason = self.reason
        elif isinstance(self.reason, str):
            reason = self.reason
        elif isinstance(self.reason, str):
            reason = self.reason
        else:
            reason = self.reason

        message: None | str | Unset
        if isinstance(self.message, Unset):
            message = UNSET
        else:
            message = self.message

        reserved_for: dict[str, Any] | None | Unset
        if isinstance(self.reserved_for, Unset):
            reserved_for = UNSET
        elif isinstance(self.reserved_for, InterconnectTagCheckReservedForType0):
            reserved_for = self.reserved_for.to_dict()
        else:
            reserved_for = self.reserved_for

        held_by: dict[str, Any] | None | Unset
        if isinstance(self.held_by, Unset):
            held_by = UNSET
        elif isinstance(self.held_by, InterconnectTagHolder):
            held_by = self.held_by.to_dict()
        else:
            held_by = self.held_by


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "tag": tag,
            "available": available,
            "warnings": warnings,
        })
        if reason is not UNSET:
            field_dict["reason"] = reason
        if message is not UNSET:
            field_dict["message"] = message
        if reserved_for is not UNSET:
            field_dict["reservedFor"] = reserved_for
        if held_by is not UNSET:
            field_dict["heldBy"] = held_by

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.interconnect_tag_check_reserved_for_type_0 import InterconnectTagCheckReservedForType0 # noqa: PLC0415
        from ..models.interconnect_tag_check_warnings_item import InterconnectTagCheckWarningsItem # noqa: PLC0415
        from ..models.interconnect_tag_holder import InterconnectTagHolder # noqa: PLC0415
        d = dict(src_dict)
        tag = d.pop("tag")

        available = d.pop("available")

        warnings = []
        _warnings = d.pop("warnings")
        for warnings_item_data in (_warnings):
            warnings_item = InterconnectTagCheckWarningsItem.from_dict(warnings_item_data)



            warnings.append(warnings_item)


        def _parse_reason(data: object) -> InterconnectTagCheckReasonType1 | InterconnectTagCheckReasonType2Type1 | InterconnectTagCheckReasonType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reason_type_1 = check_interconnect_tag_check_reason_type_1(data)



                return reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reason_type_2_type_1 = check_interconnect_tag_check_reason_type_2_type_1(data)



                return reason_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reason_type_3_type_1 = check_interconnect_tag_check_reason_type_3_type_1(data)



                return reason_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(InterconnectTagCheckReasonType1 | InterconnectTagCheckReasonType2Type1 | InterconnectTagCheckReasonType3Type1 | None | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        def _parse_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        message = _parse_message(d.pop("message", UNSET))


        def _parse_reserved_for(data: object) -> InterconnectTagCheckReservedForType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                reserved_for_type_0 = InterconnectTagCheckReservedForType0.from_dict(data)



                return reserved_for_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(InterconnectTagCheckReservedForType0 | None | Unset, data)

        reserved_for = _parse_reserved_for(d.pop("reservedFor", UNSET))


        def _parse_held_by(data: object) -> InterconnectTagHolder | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                held_by_type_0 = InterconnectTagHolder.from_dict(data)



                return held_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(InterconnectTagHolder | None | Unset, data)

        held_by = _parse_held_by(d.pop("heldBy", UNSET))


        interconnect_tag_check = cls(
            tag=tag,
            available=available,
            warnings=warnings,
            reason=reason,
            message=message,
            reserved_for=reserved_for,
            held_by=held_by,
        )


        interconnect_tag_check.additional_properties = d
        return interconnect_tag_check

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
