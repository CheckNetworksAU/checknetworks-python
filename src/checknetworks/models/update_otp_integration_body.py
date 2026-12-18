from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_otp_integration_body_sender_kind import check_update_otp_integration_body_sender_kind
from ..models.update_otp_integration_body_sender_kind import UpdateOtpIntegrationBodySenderKind
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateOtpIntegrationBody")



@_attrs_define
class UpdateOtpIntegrationBody:
    """ 
        Attributes:
            name (str | Unset):  Example: Contoso staff sign-in.
            sender_kind (UpdateOtpIntegrationBodySenderKind | Unset):  Example: alpha.
            sender (None | str | Unset): Required with `alpha` or `number`. Example: Contoso.
            monthly_cap (int | None | Unset):  Example: 8000.
     """

    name: str | Unset = UNSET
    sender_kind: UpdateOtpIntegrationBodySenderKind | Unset = UNSET
    sender: None | str | Unset = UNSET
    monthly_cap: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        sender_kind: str | Unset = UNSET
        if not isinstance(self.sender_kind, Unset):
            sender_kind = self.sender_kind


        sender: None | str | Unset
        if isinstance(self.sender, Unset):
            sender = UNSET
        else:
            sender = self.sender

        monthly_cap: int | None | Unset
        if isinstance(self.monthly_cap, Unset):
            monthly_cap = UNSET
        else:
            monthly_cap = self.monthly_cap


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if sender_kind is not UNSET:
            field_dict["senderKind"] = sender_kind
        if sender is not UNSET:
            field_dict["sender"] = sender
        if monthly_cap is not UNSET:
            field_dict["monthlyCap"] = monthly_cap

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        _sender_kind = d.pop("senderKind", UNSET)
        sender_kind: UpdateOtpIntegrationBodySenderKind | Unset
        if isinstance(_sender_kind,  Unset):
            sender_kind = UNSET
        else:
            sender_kind = check_update_otp_integration_body_sender_kind(_sender_kind)




        def _parse_sender(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sender = _parse_sender(d.pop("sender", UNSET))


        def _parse_monthly_cap(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        monthly_cap = _parse_monthly_cap(d.pop("monthlyCap", UNSET))


        update_otp_integration_body = cls(
            name=name,
            sender_kind=sender_kind,
            sender=sender,
            monthly_cap=monthly_cap,
        )


        update_otp_integration_body.additional_properties = d
        return update_otp_integration_body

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
