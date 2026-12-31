from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.transfer_authority import TransferAuthority





T = TypeVar("T", bound="ReverseDataTransferDisputeBody")



@_attrs_define
class ReverseDataTransferDisputeBody:
    """ 
        Attributes:
            asked_on (datetime.date): The day your end user asked for the service back. Example: 2026-12-30.
            consent (bool): Confirms your end user wants the service back with you. Must be `true`. Example: True.
            transfer_authority (TransferAuthority): Who authorised a transfer, and how you checked them. The
                Telecommunications Consumer Protections Code has this record kept for at least two years, so we keep it with the
                order. It is never sent to the carrier. Do not send ID document numbers.
     """

    asked_on: datetime.date
    consent: bool
    transfer_authority: TransferAuthority
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.transfer_authority import TransferAuthority # noqa: PLC0415
        asked_on = self.asked_on.isoformat()

        consent = self.consent

        transfer_authority = self.transfer_authority.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "askedOn": asked_on,
            "consent": consent,
            "transferAuthority": transfer_authority,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.transfer_authority import TransferAuthority # noqa: PLC0415
        d = dict(src_dict)
        asked_on = datetime.date.fromisoformat(d.pop("askedOn"))




        consent = d.pop("consent")

        transfer_authority = TransferAuthority.from_dict(d.pop("transferAuthority"))




        reverse_data_transfer_dispute_body = cls(
            asked_on=asked_on,
            consent=consent,
            transfer_authority=transfer_authority,
        )


        reverse_data_transfer_dispute_body.additional_properties = d
        return reverse_data_transfer_dispute_body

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
