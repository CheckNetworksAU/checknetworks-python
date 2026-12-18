from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_otp_integration_body_sender_kind_type_1 import check_create_otp_integration_body_sender_kind_type_1
from ..models.create_otp_integration_body_sender_kind_type_1 import CreateOtpIntegrationBodySenderKindType1
from ..models.create_otp_integration_body_sender_kind_type_2_type_1 import check_create_otp_integration_body_sender_kind_type_2_type_1
from ..models.create_otp_integration_body_sender_kind_type_2_type_1 import CreateOtpIntegrationBodySenderKindType2Type1
from ..models.create_otp_integration_body_sender_kind_type_3_type_1 import check_create_otp_integration_body_sender_kind_type_3_type_1
from ..models.create_otp_integration_body_sender_kind_type_3_type_1 import CreateOtpIntegrationBodySenderKindType3Type1
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="CreateOtpIntegrationBody")



@_attrs_define
class CreateOtpIntegrationBody:
    """ 
        Attributes:
            tenant_id (UUID): The Entra tenant's ID. Example: 3f9a1c2e-8b7d-4e6f-a5c4-1d2e3f4a5b6c.
            name (str): Your name for it. Example: Contoso staff sign-in.
            end_user (None | str | Unset): The number of the end user it is for. Omit it for your own. Example: 100245.
            sender_kind (CreateOtpIntegrationBodySenderKindType1 | CreateOtpIntegrationBodySenderKindType2Type1 |
                CreateOtpIntegrationBodySenderKindType3Type1 | None | Unset): Who its SMS codes come from. `shared` when it is
                not sent. Example: shared.
            sender (None | str | Unset): The approved Alpha Sender ID or number, for `alpha` or `number`.
            monthly_cap (int | None | Unset): The most codes it sends in a calendar month. Omit it for no cap. Example:
                5000.
     """

    tenant_id: UUID
    name: str
    end_user: None | str | Unset = UNSET
    sender_kind: CreateOtpIntegrationBodySenderKindType1 | CreateOtpIntegrationBodySenderKindType2Type1 | CreateOtpIntegrationBodySenderKindType3Type1 | None | Unset = UNSET
    sender: None | str | Unset = UNSET
    monthly_cap: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        tenant_id = str(self.tenant_id)

        name = self.name

        end_user: None | str | Unset
        if isinstance(self.end_user, Unset):
            end_user = UNSET
        else:
            end_user = self.end_user

        sender_kind: None | str | Unset
        if isinstance(self.sender_kind, Unset):
            sender_kind = UNSET
        elif isinstance(self.sender_kind, str):
            sender_kind = self.sender_kind
        elif isinstance(self.sender_kind, str):
            sender_kind = self.sender_kind
        elif isinstance(self.sender_kind, str):
            sender_kind = self.sender_kind
        else:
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
            "tenantId": tenant_id,
            "name": name,
        })
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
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
        tenant_id = UUID(d.pop("tenantId"))




        name = d.pop("name")

        def _parse_end_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user = _parse_end_user(d.pop("endUser", UNSET))


        def _parse_sender_kind(data: object) -> CreateOtpIntegrationBodySenderKindType1 | CreateOtpIntegrationBodySenderKindType2Type1 | CreateOtpIntegrationBodySenderKindType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sender_kind_type_1 = check_create_otp_integration_body_sender_kind_type_1(data)



                return sender_kind_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sender_kind_type_2_type_1 = check_create_otp_integration_body_sender_kind_type_2_type_1(data)



                return sender_kind_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sender_kind_type_3_type_1 = check_create_otp_integration_body_sender_kind_type_3_type_1(data)



                return sender_kind_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateOtpIntegrationBodySenderKindType1 | CreateOtpIntegrationBodySenderKindType2Type1 | CreateOtpIntegrationBodySenderKindType3Type1 | None | Unset, data)

        sender_kind = _parse_sender_kind(d.pop("senderKind", UNSET))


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


        create_otp_integration_body = cls(
            tenant_id=tenant_id,
            name=name,
            end_user=end_user,
            sender_kind=sender_kind,
            sender=sender,
            monthly_cap=monthly_cap,
        )


        create_otp_integration_body.additional_properties = d
        return create_otp_integration_body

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
