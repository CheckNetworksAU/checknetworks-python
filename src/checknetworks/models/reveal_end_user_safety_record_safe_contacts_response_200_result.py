from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.end_user_address import EndUserAddress





T = TypeVar("T", bound="RevealEndUserSafetyRecordSafeContactsResponse200Result")



@_attrs_define
class RevealEndUserSafetyRecordSafeContactsResponse200Result:
    """ 
        Attributes:
            id (UUID): The record's public id.
            safe_contact_number (None | str | Unset):
            safe_contact_email (None | str | Unset):
            safe_postal_address (EndUserAddress | None | Unset):
     """

    id: UUID
    safe_contact_number: None | str | Unset = UNSET
    safe_contact_email: None | str | Unset = UNSET
    safe_postal_address: EndUserAddress | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.end_user_address import EndUserAddress # noqa: PLC0415
        id = str(self.id)

        safe_contact_number: None | str | Unset
        if isinstance(self.safe_contact_number, Unset):
            safe_contact_number = UNSET
        else:
            safe_contact_number = self.safe_contact_number

        safe_contact_email: None | str | Unset
        if isinstance(self.safe_contact_email, Unset):
            safe_contact_email = UNSET
        else:
            safe_contact_email = self.safe_contact_email

        safe_postal_address: dict[str, Any] | None | Unset
        if isinstance(self.safe_postal_address, Unset):
            safe_postal_address = UNSET
        elif isinstance(self.safe_postal_address, EndUserAddress):
            safe_postal_address = self.safe_postal_address.to_dict()
        else:
            safe_postal_address = self.safe_postal_address


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
        })
        if safe_contact_number is not UNSET:
            field_dict["safeContactNumber"] = safe_contact_number
        if safe_contact_email is not UNSET:
            field_dict["safeContactEmail"] = safe_contact_email
        if safe_postal_address is not UNSET:
            field_dict["safePostalAddress"] = safe_postal_address

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.end_user_address import EndUserAddress # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        def _parse_safe_contact_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        safe_contact_number = _parse_safe_contact_number(d.pop("safeContactNumber", UNSET))


        def _parse_safe_contact_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        safe_contact_email = _parse_safe_contact_email(d.pop("safeContactEmail", UNSET))


        def _parse_safe_postal_address(data: object) -> EndUserAddress | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                safe_postal_address_type_0 = EndUserAddress.from_dict(data)



                return safe_postal_address_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserAddress | None | Unset, data)

        safe_postal_address = _parse_safe_postal_address(d.pop("safePostalAddress", UNSET))


        reveal_end_user_safety_record_safe_contacts_response_200_result = cls(
            id=id,
            safe_contact_number=safe_contact_number,
            safe_contact_email=safe_contact_email,
            safe_postal_address=safe_postal_address,
        )


        reveal_end_user_safety_record_safe_contacts_response_200_result.additional_properties = d
        return reveal_end_user_safety_record_safe_contacts_response_200_result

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
