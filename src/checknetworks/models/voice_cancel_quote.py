from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.voice_cancel_quote_lines_item import VoiceCancelQuoteLinesItem





T = TypeVar("T", bound="VoiceCancelQuote")



@_attrs_define
class VoiceCancelQuote:
    """ What cancelling a SIP trunk or residential line now would charge, and whether its numbers stop the cancel. It uses
    the same early termination quotes the cancel bills.

        Attributes:
            id (str): The trunk or line, as you named it in the path. Example: r800321-3fa9c1.
            currency (str):  Example: AUD.
            charge_ex_gst (str): The whole early termination charge, in dollars ex GST. The cancel asks you to accept this
                charge with `acknowledgeEarlyTermination=true`. Example: 123.45.
            charge_gst (str):  Example: 12.35.
            charge_inc_gst (str):  Example: 135.80.
            charge_waived (bool): True when we waived the charge, so it is `0.00` though still in contract.
            contract_ends_on (datetime.date | None): The day the contract ends. Null when nothing is charged.
            live_numbers (int): Numbers on it that stop the cancel. A lone number that is its default caller ID does not
                count: it is released with the cancel.
            cancellable (bool): False while `liveNumbers` is above 0.
            blocked_reason (None | str): Why the cancel would be refused now, or null.
            lines (list[VoiceCancelQuoteLinesItem]): One line for each subscription in contract.
     """

    id: str
    currency: str
    charge_ex_gst: str
    charge_gst: str
    charge_inc_gst: str
    charge_waived: bool
    contract_ends_on: datetime.date | None
    live_numbers: int
    cancellable: bool
    blocked_reason: None | str
    lines: list[VoiceCancelQuoteLinesItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.voice_cancel_quote_lines_item import VoiceCancelQuoteLinesItem # noqa: PLC0415
        id = self.id

        currency = self.currency

        charge_ex_gst = self.charge_ex_gst

        charge_gst = self.charge_gst

        charge_inc_gst = self.charge_inc_gst

        charge_waived = self.charge_waived

        contract_ends_on: None | str
        if isinstance(self.contract_ends_on, datetime.date):
            contract_ends_on = self.contract_ends_on.isoformat()
        else:
            contract_ends_on = self.contract_ends_on

        live_numbers = self.live_numbers

        cancellable = self.cancellable

        blocked_reason: None | str
        blocked_reason = self.blocked_reason

        lines = []
        for lines_item_data in self.lines:
            lines_item = lines_item_data.to_dict()
            lines.append(lines_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "currency": currency,
            "chargeExGst": charge_ex_gst,
            "chargeGst": charge_gst,
            "chargeIncGst": charge_inc_gst,
            "chargeWaived": charge_waived,
            "contractEndsOn": contract_ends_on,
            "liveNumbers": live_numbers,
            "cancellable": cancellable,
            "blockedReason": blocked_reason,
            "lines": lines,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.voice_cancel_quote_lines_item import VoiceCancelQuoteLinesItem # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        currency = d.pop("currency")

        charge_ex_gst = d.pop("chargeExGst")

        charge_gst = d.pop("chargeGst")

        charge_inc_gst = d.pop("chargeIncGst")

        charge_waived = d.pop("chargeWaived")

        def _parse_contract_ends_on(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contract_ends_on_type_0 = datetime.date.fromisoformat(data)



                return contract_ends_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        contract_ends_on = _parse_contract_ends_on(d.pop("contractEndsOn"))


        live_numbers = d.pop("liveNumbers")

        cancellable = d.pop("cancellable")

        def _parse_blocked_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        blocked_reason = _parse_blocked_reason(d.pop("blockedReason"))


        lines = []
        _lines = d.pop("lines")
        for lines_item_data in (_lines):
            lines_item = VoiceCancelQuoteLinesItem.from_dict(lines_item_data)



            lines.append(lines_item)


        voice_cancel_quote = cls(
            id=id,
            currency=currency,
            charge_ex_gst=charge_ex_gst,
            charge_gst=charge_gst,
            charge_inc_gst=charge_inc_gst,
            charge_waived=charge_waived,
            contract_ends_on=contract_ends_on,
            live_numbers=live_numbers,
            cancellable=cancellable,
            blocked_reason=blocked_reason,
            lines=lines,
        )


        voice_cancel_quote.additional_properties = d
        return voice_cancel_quote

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
