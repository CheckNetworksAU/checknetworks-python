from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.get_account_summary_response_200_result_data_services import GetAccountSummaryResponse200ResultDataServices
  from ..models.get_account_summary_response_200_result_needs_attention_item import GetAccountSummaryResponse200ResultNeedsAttentionItem
  from ..models.get_account_summary_response_200_result_sms import GetAccountSummaryResponse200ResultSms





T = TypeVar("T", bound="GetAccountSummaryResponse200Result")



@_attrs_define
class GetAccountSummaryResponse200Result:
    """ 
        Attributes:
            trunks (int): Your SIP trunks. Residential lines are not counted.
            numbers (int):
            data_services (GetAccountSummaryResponse200ResultDataServices):
            open_orders (int): Every kind of order still in progress.
            open_tickets (int): Open and pending support tickets.
            open_outages (int): Outages affecting your services that are not yet resolved.
            needs_attention (list[GetAccountSummaryResponse200ResultNeedsAttentionItem]):
            sms (GetAccountSummaryResponse200ResultSms): Whether your account may send SMS, and its latest request to
                activate SMS. See `POST /sms/activation-requests`.
     """

    trunks: int
    numbers: int
    data_services: GetAccountSummaryResponse200ResultDataServices
    open_orders: int
    open_tickets: int
    open_outages: int
    needs_attention: list[GetAccountSummaryResponse200ResultNeedsAttentionItem]
    sms: GetAccountSummaryResponse200ResultSms
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_account_summary_response_200_result_data_services import GetAccountSummaryResponse200ResultDataServices # noqa: PLC0415
        from ..models.get_account_summary_response_200_result_needs_attention_item import GetAccountSummaryResponse200ResultNeedsAttentionItem # noqa: PLC0415
        from ..models.get_account_summary_response_200_result_sms import GetAccountSummaryResponse200ResultSms # noqa: PLC0415
        trunks = self.trunks

        numbers = self.numbers

        data_services = self.data_services.to_dict()

        open_orders = self.open_orders

        open_tickets = self.open_tickets

        open_outages = self.open_outages

        needs_attention = []
        for needs_attention_item_data in self.needs_attention:
            needs_attention_item = needs_attention_item_data.to_dict()
            needs_attention.append(needs_attention_item)



        sms = self.sms.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "trunks": trunks,
            "numbers": numbers,
            "dataServices": data_services,
            "openOrders": open_orders,
            "openTickets": open_tickets,
            "openOutages": open_outages,
            "needsAttention": needs_attention,
            "sms": sms,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_account_summary_response_200_result_data_services import GetAccountSummaryResponse200ResultDataServices # noqa: PLC0415
        from ..models.get_account_summary_response_200_result_needs_attention_item import GetAccountSummaryResponse200ResultNeedsAttentionItem # noqa: PLC0415
        from ..models.get_account_summary_response_200_result_sms import GetAccountSummaryResponse200ResultSms # noqa: PLC0415
        d = dict(src_dict)
        trunks = d.pop("trunks")

        numbers = d.pop("numbers")

        data_services = GetAccountSummaryResponse200ResultDataServices.from_dict(d.pop("dataServices"))




        open_orders = d.pop("openOrders")

        open_tickets = d.pop("openTickets")

        open_outages = d.pop("openOutages")

        needs_attention = []
        _needs_attention = d.pop("needsAttention")
        for needs_attention_item_data in (_needs_attention):
            needs_attention_item = GetAccountSummaryResponse200ResultNeedsAttentionItem.from_dict(needs_attention_item_data)



            needs_attention.append(needs_attention_item)


        sms = GetAccountSummaryResponse200ResultSms.from_dict(d.pop("sms"))




        get_account_summary_response_200_result = cls(
            trunks=trunks,
            numbers=numbers,
            data_services=data_services,
            open_orders=open_orders,
            open_tickets=open_tickets,
            open_outages=open_outages,
            needs_attention=needs_attention,
            sms=sms,
        )


        get_account_summary_response_200_result.additional_properties = d
        return get_account_summary_response_200_result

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
