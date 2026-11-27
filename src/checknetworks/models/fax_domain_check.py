from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.fax_domain_check_inbound import FaxDomainCheckInbound
  from ..models.fax_domain_check_outbound import FaxDomainCheckOutbound





T = TypeVar("T", bound="FaxDomainCheck")



@_attrs_define
class FaxDomainCheck:
    """ A fax domain checked both ways. Nothing is stored.

        Attributes:
            domain (str):  Example: fax.example.com.au.
            inbound (FaxDomainCheckInbound): Whether mail to `<number>@` the domain reaches us, from its public MX records.
                `ok` means it is delivered to us directly. `forwarding` means it points elsewhere. That works if the mail is
                forwarded to us. Send a test fax by email to be sure. `fail` means there is no MX record. `error` means the
                lookup failed.
            outbound (FaxDomainCheckOutbound): Whether mail from the domain is accepted. We cannot read that from here, so
                it is always `unknown`. Ask us to confirm it.
     """

    domain: str
    inbound: FaxDomainCheckInbound
    outbound: FaxDomainCheckOutbound
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.fax_domain_check_inbound import FaxDomainCheckInbound # noqa: PLC0415
        from ..models.fax_domain_check_outbound import FaxDomainCheckOutbound # noqa: PLC0415
        domain = self.domain

        inbound = self.inbound.to_dict()

        outbound = self.outbound.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "domain": domain,
            "inbound": inbound,
            "outbound": outbound,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.fax_domain_check_inbound import FaxDomainCheckInbound # noqa: PLC0415
        from ..models.fax_domain_check_outbound import FaxDomainCheckOutbound # noqa: PLC0415
        d = dict(src_dict)
        domain = d.pop("domain")

        inbound = FaxDomainCheckInbound.from_dict(d.pop("inbound"))




        outbound = FaxDomainCheckOutbound.from_dict(d.pop("outbound"))




        fax_domain_check = cls(
            domain=domain,
            inbound=inbound,
            outbound=outbound,
        )


        fax_domain_check.additional_properties = d
        return fax_domain_check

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
