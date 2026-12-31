from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.ticket_summary_related_service_type_0_type import check_ticket_summary_related_service_type_0_type
from ..models.ticket_summary_related_service_type_0_type import TicketSummaryRelatedServiceType0Type
from typing import cast






T = TypeVar("T", bound="TicketSummaryRelatedServiceType0")



@_attrs_define
class TicketSummaryRelatedServiceType0:
    """ What the ticket is linked to, by the same public reference `POST /tickets` takes. That is a data service's PRI (its
    AVC when it has none), a trunk's or a Residential Line's SIP username (its id when it has none), a Teams Direct
    Routing service's label, a number in E.164 without the `+`, an IP transit service's service number, an invoice
    number, or the id of any other kind of service. Null when the ticket is linked to none of these.

        Attributes:
            type_ (TicketSummaryRelatedServiceType0Type):
            ref (str):  Example: PRI000123456789.
     """

    type_: TicketSummaryRelatedServiceType0Type
    ref: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_: str = self.type_

        ref = self.ref


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
            "ref": ref,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = check_ticket_summary_related_service_type_0_type(d.pop("type"))




        ref = d.pop("ref")

        ticket_summary_related_service_type_0 = cls(
            type_=type_,
            ref=ref,
        )


        ticket_summary_related_service_type_0.additional_properties = d
        return ticket_summary_related_service_type_0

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
