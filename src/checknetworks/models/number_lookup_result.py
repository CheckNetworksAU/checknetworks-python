from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.number_lookup_result_source import check_number_lookup_result_source
from ..models.number_lookup_result_source import NumberLookupResultSource
from typing import cast
import datetime






T = TypeVar("T", bound="NumberLookupResult")



@_attrs_define
class NumberLookupResult:
    """ What the number register says about one Australian number, as the portal's Number Lookup shows it.

        Attributes:
            number (str): The number as it is dialled in Australia. Example: 0731306460.
            e164 (str): E.164 digits, with no leading `+`. Example: 61731306460.
            assigned_carrier (None | str): The carrier the number's block was assigned to.
            current_carrier (None | str): The carrier that serves the number now. It differs from `assignedCarrier` when the
                number has ported.
            numbering_area (None | str): The number's numbering area.
            ported_action_indicator (None | str): The register's ported action indicator. A blank is a real state; null
                means the register has no entry.
            already_porting (bool | None): Whether a port of the number is in progress. Null when the register could not
                say. `reason` says why. For a mobile, it is not an Australian fixed line.
            held_by_us (bool): True when the number is already on our books.
            portable (bool | None): A hint only, worked out from `alreadyPorting` and `heldByUs`. It is false when we hold
                the number or a port is already in progress. It is true when neither applies. It is null when the register could
                not say. It does not check that a port will be accepted.
            reason (None | str): The register's own explanation, when it gave one.
            source (NumberLookupResultSource): Where the answer came from: `register` is our copy of the carrier register,
                `carrier` a live lookup at the carrier.
            as_at (datetime.datetime | None): How current the answer is, the register file's date or the time it was asked.
     """

    number: str
    e164: str
    assigned_carrier: None | str
    current_carrier: None | str
    numbering_area: None | str
    ported_action_indicator: None | str
    already_porting: bool | None
    held_by_us: bool
    portable: bool | None
    reason: None | str
    source: NumberLookupResultSource
    as_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        number = self.number

        e164 = self.e164

        assigned_carrier: None | str
        assigned_carrier = self.assigned_carrier

        current_carrier: None | str
        current_carrier = self.current_carrier

        numbering_area: None | str
        numbering_area = self.numbering_area

        ported_action_indicator: None | str
        ported_action_indicator = self.ported_action_indicator

        already_porting: bool | None
        already_porting = self.already_porting

        held_by_us = self.held_by_us

        portable: bool | None
        portable = self.portable

        reason: None | str
        reason = self.reason

        source: str = self.source

        as_at: None | str
        if isinstance(self.as_at, datetime.datetime):
            as_at = self.as_at.isoformat()
        else:
            as_at = self.as_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "number": number,
            "e164": e164,
            "assignedCarrier": assigned_carrier,
            "currentCarrier": current_carrier,
            "numberingArea": numbering_area,
            "portedActionIndicator": ported_action_indicator,
            "alreadyPorting": already_porting,
            "heldByUs": held_by_us,
            "portable": portable,
            "reason": reason,
            "source": source,
            "asAt": as_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        number = d.pop("number")

        e164 = d.pop("e164")

        def _parse_assigned_carrier(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        assigned_carrier = _parse_assigned_carrier(d.pop("assignedCarrier"))


        def _parse_current_carrier(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        current_carrier = _parse_current_carrier(d.pop("currentCarrier"))


        def _parse_numbering_area(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        numbering_area = _parse_numbering_area(d.pop("numberingArea"))


        def _parse_ported_action_indicator(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        ported_action_indicator = _parse_ported_action_indicator(d.pop("portedActionIndicator"))


        def _parse_already_porting(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        already_porting = _parse_already_porting(d.pop("alreadyPorting"))


        held_by_us = d.pop("heldByUs")

        def _parse_portable(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        portable = _parse_portable(d.pop("portable"))


        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))


        source = check_number_lookup_result_source(d.pop("source"))




        def _parse_as_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                as_at_type_0 = datetime.datetime.fromisoformat(data)



                return as_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        as_at = _parse_as_at(d.pop("asAt"))


        number_lookup_result = cls(
            number=number,
            e164=e164,
            assigned_carrier=assigned_carrier,
            current_carrier=current_carrier,
            numbering_area=numbering_area,
            ported_action_indicator=ported_action_indicator,
            already_porting=already_porting,
            held_by_us=held_by_us,
            portable=portable,
            reason=reason,
            source=source,
            as_at=as_at,
        )


        number_lookup_result.additional_properties = d
        return number_lookup_result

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
