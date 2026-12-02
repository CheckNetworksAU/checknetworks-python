from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.transit_cease_quote_lines_item import TransitCeaseQuoteLinesItem





T = TypeVar("T", bound="TransitCeaseQuote")



@_attrs_define
class TransitCeaseQuote:
    """ What ceasing an IP transit service today charges. It uses the same early termination quotes the cease bills: the
    total here is the charge `DELETE /transit/services/{serviceNumber}` asks you to accept.

        Attributes:
            service_number (str):  Example: IPT612021859279.
            ceasable (bool): Whether the service can be ceased from its state now.
            currency (str):  Example: AUD.
            charge_ex_gst (str): The whole early termination charge, in dollars ex GST. Example: 300.00.
            charge_gst (str):  Example: 30.00.
            charge_inc_gst (str):  Example: 330.00.
            charge_waived (bool): True when we waived every charge, so it is `0.00` though the service is still in its term.
            lines (list[TransitCeaseQuoteLinesItem]): One line per subscription that pays for the service, such as the
                commit and the burst.
     """

    service_number: str
    ceasable: bool
    currency: str
    charge_ex_gst: str
    charge_gst: str
    charge_inc_gst: str
    charge_waived: bool
    lines: list[TransitCeaseQuoteLinesItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.transit_cease_quote_lines_item import TransitCeaseQuoteLinesItem # noqa: PLC0415
        service_number = self.service_number

        ceasable = self.ceasable

        currency = self.currency

        charge_ex_gst = self.charge_ex_gst

        charge_gst = self.charge_gst

        charge_inc_gst = self.charge_inc_gst

        charge_waived = self.charge_waived

        lines = []
        for lines_item_data in self.lines:
            lines_item = lines_item_data.to_dict()
            lines.append(lines_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceNumber": service_number,
            "ceasable": ceasable,
            "currency": currency,
            "chargeExGst": charge_ex_gst,
            "chargeGst": charge_gst,
            "chargeIncGst": charge_inc_gst,
            "chargeWaived": charge_waived,
            "lines": lines,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.transit_cease_quote_lines_item import TransitCeaseQuoteLinesItem # noqa: PLC0415
        d = dict(src_dict)
        service_number = d.pop("serviceNumber")

        ceasable = d.pop("ceasable")

        currency = d.pop("currency")

        charge_ex_gst = d.pop("chargeExGst")

        charge_gst = d.pop("chargeGst")

        charge_inc_gst = d.pop("chargeIncGst")

        charge_waived = d.pop("chargeWaived")

        lines = []
        _lines = d.pop("lines")
        for lines_item_data in (_lines):
            lines_item = TransitCeaseQuoteLinesItem.from_dict(lines_item_data)



            lines.append(lines_item)


        transit_cease_quote = cls(
            service_number=service_number,
            ceasable=ceasable,
            currency=currency,
            charge_ex_gst=charge_ex_gst,
            charge_gst=charge_gst,
            charge_inc_gst=charge_inc_gst,
            charge_waived=charge_waived,
            lines=lines,
        )


        transit_cease_quote.additional_properties = d
        return transit_cease_quote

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
