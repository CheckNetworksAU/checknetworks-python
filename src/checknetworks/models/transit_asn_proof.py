from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="TransitAsnProof")



@_attrs_define
class TransitAsnProof:
    """ A code we emailed to prove you hold an AS number.

        Attributes:
            id (int): The proof's id, as `POST /transit/asn-proofs/{proofId}/check` and `POST /transit/orders` take it.
                Example: 812.
            asn (int):  Example: 64500.
            sent_to (str): The contact the code went to, masked. Example: n***@ex***.net.
            expires_at (datetime.datetime): When the code stops working.
            verified (bool): False until the code is checked.
     """

    id: int
    asn: int
    sent_to: str
    expires_at: datetime.datetime
    verified: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        asn = self.asn

        sent_to = self.sent_to

        expires_at = self.expires_at.isoformat()

        verified = self.verified


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "asn": asn,
            "sentTo": sent_to,
            "expiresAt": expires_at,
            "verified": verified,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        asn = d.pop("asn")

        sent_to = d.pop("sentTo")

        expires_at = datetime.datetime.fromisoformat(d.pop("expiresAt"))




        verified = d.pop("verified")

        transit_asn_proof = cls(
            id=id,
            asn=asn,
            sent_to=sent_to,
            expires_at=expires_at,
            verified=verified,
        )


        transit_asn_proof.additional_properties = d
        return transit_asn_proof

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
