from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.get_data_service_disconnect_quote_response_200_result_lines_item import GetDataServiceDisconnectQuoteResponse200ResultLinesItem





T = TypeVar("T", bound="GetDataServiceDisconnectQuoteResponse200Result")



@_attrs_define
class GetDataServiceDisconnectQuoteResponse200Result:
    """ 
        Attributes:
            id (str): The service's product reference. Example: PRI000123456789.
            cease_on (datetime.date):
            currency (str):  Example: AUD.
            charge_ex_gst (str): The whole early termination charge, in dollars ex GST. Example: 123.45.
            charge_gst (str):  Example: 12.35.
            charge_inc_gst (str):  Example: 135.80.
            charge_waived (bool): True when we waived the early termination charge, so the charge is `0.00` though the
                service is still in its term.
            lines (list[GetDataServiceDisconnectQuoteResponse200ResultLinesItem]):
     """

    id: str
    cease_on: datetime.date
    currency: str
    charge_ex_gst: str
    charge_gst: str
    charge_inc_gst: str
    charge_waived: bool
    lines: list[GetDataServiceDisconnectQuoteResponse200ResultLinesItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_data_service_disconnect_quote_response_200_result_lines_item import GetDataServiceDisconnectQuoteResponse200ResultLinesItem # noqa: PLC0415
        id = self.id

        cease_on = self.cease_on.isoformat()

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
            "id": id,
            "ceaseOn": cease_on,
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
        from ..models.get_data_service_disconnect_quote_response_200_result_lines_item import GetDataServiceDisconnectQuoteResponse200ResultLinesItem # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        cease_on = datetime.date.fromisoformat(d.pop("ceaseOn"))




        currency = d.pop("currency")

        charge_ex_gst = d.pop("chargeExGst")

        charge_gst = d.pop("chargeGst")

        charge_inc_gst = d.pop("chargeIncGst")

        charge_waived = d.pop("chargeWaived")

        lines = []
        _lines = d.pop("lines")
        for lines_item_data in (_lines):
            lines_item = GetDataServiceDisconnectQuoteResponse200ResultLinesItem.from_dict(lines_item_data)



            lines.append(lines_item)


        get_data_service_disconnect_quote_response_200_result = cls(
            id=id,
            cease_on=cease_on,
            currency=currency,
            charge_ex_gst=charge_ex_gst,
            charge_gst=charge_gst,
            charge_inc_gst=charge_inc_gst,
            charge_waived=charge_waived,
            lines=lines,
        )


        get_data_service_disconnect_quote_response_200_result.additional_properties = d
        return get_data_service_disconnect_quote_response_200_result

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
