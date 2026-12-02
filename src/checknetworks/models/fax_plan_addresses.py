from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.fax_plan_addresses_receive_at_item import FaxPlanAddressesReceiveAtItem





T = TypeVar("T", bound="FaxPlanAddresses")



@_attrs_define
class FaxPlanAddresses:
    """ The email addresses the plan works through. To send a fax, an authorised sender emails the document to the
    destination fax number at `sendToDomain`. A fax received on one of the plan's numbers is emailed to that number's
    `emails`. Nothing here is set on the plan itself: it comes from your fax domain, the plan's sender addresses and
    each number's routing.

        Attributes:
            send_to_domain (str): The domain a fax is emailed to. It is your own fax domain when you have set one with
                `PATCH /fax/settings`, else ours. Example: fax.example.com.
            send_to (str): The address to email a fax to, with `{number}` in place of the destination fax number. Replace
                `{number}` with the number you are faxing, such as `0255501234`. Example: {number}@fax.example.com.
            senders (list[str]): The addresses allowed to email a fax on this plan, in alphabetical order. Mail from any
                other address is refused. They are the plan's sender addresses, as `GET /fax/plans/{planId}/senders` lists them.
                A closed plan has none. It is empty for an end user's key, which cannot read the plan's sender addresses.
                Example: ['accounts@example.com'].
            receive_at (list[FaxPlanAddressesReceiveAtItem]): One row for each number on the plan, in number order, with
                where a fax received on it is emailed. A closed plan has no numbers, so this is empty.
     """

    send_to_domain: str
    send_to: str
    senders: list[str]
    receive_at: list[FaxPlanAddressesReceiveAtItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.fax_plan_addresses_receive_at_item import FaxPlanAddressesReceiveAtItem # noqa: PLC0415
        send_to_domain = self.send_to_domain

        send_to = self.send_to

        senders = self.senders



        receive_at = []
        for receive_at_item_data in self.receive_at:
            receive_at_item = receive_at_item_data.to_dict()
            receive_at.append(receive_at_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "sendToDomain": send_to_domain,
            "sendTo": send_to,
            "senders": senders,
            "receiveAt": receive_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.fax_plan_addresses_receive_at_item import FaxPlanAddressesReceiveAtItem # noqa: PLC0415
        d = dict(src_dict)
        send_to_domain = d.pop("sendToDomain")

        send_to = d.pop("sendTo")

        senders = cast(list[str], d.pop("senders"))


        receive_at = []
        _receive_at = d.pop("receiveAt")
        for receive_at_item_data in (_receive_at):
            receive_at_item = FaxPlanAddressesReceiveAtItem.from_dict(receive_at_item_data)



            receive_at.append(receive_at_item)


        fax_plan_addresses = cls(
            send_to_domain=send_to_domain,
            send_to=send_to,
            senders=senders,
            receive_at=receive_at,
        )


        fax_plan_addresses.additional_properties = d
        return fax_plan_addresses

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
