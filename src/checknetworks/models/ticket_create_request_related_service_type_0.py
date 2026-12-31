from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.ticket_create_request_related_service_type_0_type import check_ticket_create_request_related_service_type_0_type
from ..models.ticket_create_request_related_service_type_0_type import TicketCreateRequestRelatedServiceType0Type
from typing import cast






T = TypeVar("T", bound="TicketCreateRequestRelatedServiceType0")



@_attrs_define
class TicketCreateRequestRelatedServiceType0:
    """ Optionally link the ticket to one of your services, or to one of your invoices for a billing question. We check the
    reference against your account. A service being set up or suspended can be named. One that has ended is a 422 on
    `relatedService.ref`. Beside `complaint`, a service must be one of that end user's own. Any other is a 422 on
    `relatedService.ref`.

        Attributes:
            type_ (TicketCreateRequestRelatedServiceType0Type): What the ticket is about. `hosted_pbx` and `private_network`
                are not available yet: until those products are on sale, each is a 422.
            ref (str): The record's public identifier. For `data` it is an NBN service reference (AVC/PRI). For `trunk` and
                `residential_line` it is the SIP username, and `trunk` takes a Residential Line's too. For
                `teams_direct_routing` it is the service's label. For `number` it is the phone number. For `transit_service` it
                is the service number. For `voice_application`, `hosted_pbx`, `fax_plan`, `vpn_user`, `vpn_group`,
                `colocation_service`, `private_network` and `interconnect` it is the id. For `invoice` it is the invoice number.
                An invoice must be one of yours that has been issued, which means issued, paid or void. A draft is a 422.
                Example: AVC000012345678.
     """

    type_: TicketCreateRequestRelatedServiceType0Type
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
        type_ = check_ticket_create_request_related_service_type_0_type(d.pop("type"))




        ref = d.pop("ref")

        ticket_create_request_related_service_type_0 = cls(
            type_=type_,
            ref=ref,
        )


        ticket_create_request_related_service_type_0.additional_properties = d
        return ticket_create_request_related_service_type_0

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
