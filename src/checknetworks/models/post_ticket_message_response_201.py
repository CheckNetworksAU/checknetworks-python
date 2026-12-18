from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.ticket_message import TicketMessage





T = TypeVar("T", bound="PostTicketMessageResponse201")



@_attrs_define
class PostTicketMessageResponse201:
    """ 
        Attributes:
            result (TicketMessage): One public entry in a ticket's conversation thread.
            new_ticket (str | Unset): Only when the ticket was closed: the reference of the new ticket your reply opened,
                which holds `result`. Example: INC-8M2D4R.
     """

    result: TicketMessage
    new_ticket: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.ticket_message import TicketMessage # noqa: PLC0415
        result = self.result.to_dict()

        new_ticket = self.new_ticket


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "result": result,
        })
        if new_ticket is not UNSET:
            field_dict["newTicket"] = new_ticket

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ticket_message import TicketMessage # noqa: PLC0415
        d = dict(src_dict)
        result = TicketMessage.from_dict(d.pop("result"))




        new_ticket = d.pop("newTicket", UNSET)

        post_ticket_message_response_201 = cls(
            result=result,
            new_ticket=new_ticket,
        )


        post_ticket_message_response_201.additional_properties = d
        return post_ticket_message_response_201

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
