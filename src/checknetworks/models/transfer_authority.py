from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.transfer_authority_verified_by import check_transfer_authority_verified_by
from ..models.transfer_authority_verified_by import TransferAuthorityVerifiedBy
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="TransferAuthority")



@_attrs_define
class TransferAuthority:
    """ Who authorised a transfer, and how you checked them. The Telecommunications Consumer Protections Code has this
    record kept for at least two years, so we keep it with the order. It is never sent to the carrier. Do not send ID
    document numbers.

        Attributes:
            name (str): The full name of the person who authorised the transfer. Example: Sam Example.
            role (str): Their role on, or relationship to, the account with the current provider. Example: Account holder.
            declared (bool): Send `true` to confirm this person told you they are authorised to transfer the service.
                Anything else is a 422.
            verified_by (TransferAuthorityVerifiedBy): How you verified them. `photoId` is photo ID sighted. `callBack` is a
                call back to a number you already knew. `oneTimeCode` is a code sent to them. `existingContact` is an authorised
                contact you already held. `other` needs a `verifiedNote`. Example: callBack.
            verified_note (None | str | Unset): How you verified them, in words. Required when `verifiedBy` is `other`.
     """

    name: str
    role: str
    declared: bool
    verified_by: TransferAuthorityVerifiedBy
    verified_note: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        role = self.role

        declared = self.declared

        verified_by: str = self.verified_by

        verified_note: None | str | Unset
        if isinstance(self.verified_note, Unset):
            verified_note = UNSET
        else:
            verified_note = self.verified_note


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "role": role,
            "declared": declared,
            "verifiedBy": verified_by,
        })
        if verified_note is not UNSET:
            field_dict["verifiedNote"] = verified_note

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        role = d.pop("role")

        declared = d.pop("declared")

        verified_by = check_transfer_authority_verified_by(d.pop("verifiedBy"))




        def _parse_verified_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        verified_note = _parse_verified_note(d.pop("verifiedNote", UNSET))


        transfer_authority = cls(
            name=name,
            role=role,
            declared=declared,
            verified_by=verified_by,
            verified_note=verified_note,
        )


        transfer_authority.additional_properties = d
        return transfer_authority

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
