from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.fax_domain_check_inbound_status import check_fax_domain_check_inbound_status
from ..models.fax_domain_check_inbound_status import FaxDomainCheckInboundStatus
from typing import cast






T = TypeVar("T", bound="FaxDomainCheckInbound")



@_attrs_define
class FaxDomainCheckInbound:
    """ Whether mail to `<number>@` the domain reaches us, from its public MX records. `ok` means it is delivered to us
    directly. `forwarding` means it points elsewhere. That works if the mail is forwarded to us. Send a test fax by
    email to be sure. `fail` means there is no MX record. `error` means the lookup failed.

        Attributes:
            status (FaxDomainCheckInboundStatus):
            detail (str):
     """

    status: FaxDomainCheckInboundStatus
    detail: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        status: str = self.status

        detail = self.detail


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
            "detail": detail,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = check_fax_domain_check_inbound_status(d.pop("status"))




        detail = d.pop("detail")

        fax_domain_check_inbound = cls(
            status=status,
            detail=detail,
        )


        fax_domain_check_inbound.additional_properties = d
        return fax_domain_check_inbound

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
