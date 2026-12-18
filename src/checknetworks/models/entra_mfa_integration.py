from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.entra_mfa_integration_paused_by_type_1 import check_entra_mfa_integration_paused_by_type_1
from ..models.entra_mfa_integration_paused_by_type_1 import EntraMfaIntegrationPausedByType1
from ..models.entra_mfa_integration_paused_by_type_2_type_1 import check_entra_mfa_integration_paused_by_type_2_type_1
from ..models.entra_mfa_integration_paused_by_type_2_type_1 import EntraMfaIntegrationPausedByType2Type1
from ..models.entra_mfa_integration_paused_by_type_3_type_1 import check_entra_mfa_integration_paused_by_type_3_type_1
from ..models.entra_mfa_integration_paused_by_type_3_type_1 import EntraMfaIntegrationPausedByType3Type1
from ..models.entra_mfa_integration_sender_kind import check_entra_mfa_integration_sender_kind
from ..models.entra_mfa_integration_sender_kind import EntraMfaIntegrationSenderKind
from ..models.entra_mfa_integration_status import check_entra_mfa_integration_status
from ..models.entra_mfa_integration_status import EntraMfaIntegrationStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="EntraMfaIntegration")



@_attrs_define
class EntraMfaIntegration:
    """ An Entra MFA integration: one Microsoft Entra tenant whose sign-in codes we send, for your account or one of your
    end users.

        Attributes:
            id (UUID): The integration's ID. Example: 5d0c8e3a-71b2-4f5e-9a4c-0b6f2d9e8a17.
            end_user (None | str): The number of the end user it is for. Null for your own. Example: 100245.
            tenant_id (UUID): The Entra tenant's ID, in lower case. It cannot change. One tenant has at most one integration
                that is not closed. Example: 3f9a1c2e-8b7d-4e6f-a5c4-1d2e3f4a5b6c.
            name (str): Your name for it. Example: Contoso staff sign-in.
            sender_kind (EntraMfaIntegrationSenderKind): Who its SMS codes come from: `shared`, our shared number, the
                default; `alpha`, an Alpha Sender ID you hold; or `number`, a number of yours. An Alpha Sender ID or number must
                be an approved sender.
            sender (None | str): The Alpha Sender ID or number its SMS codes come from. Null for the shared number.
            allowed_countries (list[str]): The countries outside Australia its codes may go to. Our team sets them, so ask
                us to change them. A body that sends this field is refused with `422`. Empty means Australia only.
            monthly_cap (int | None): The most codes it sends in a calendar month, SMS and voice together. Once it is
                reached, codes are refused with `cap_reached` until the month ends. Null for no cap. Example: 5000.
            status (EntraMfaIntegrationStatus): `active` sends codes. `paused` refuses each one with `paused`. `closed` is
                for good: its token stops working.
            has_token (bool): True when it has a working token. Issue or replace one with `POST /otp-
                integrations/{integrationId}/token`.
            paused_by (EntraMfaIntegrationPausedByType1 | EntraMfaIntegrationPausedByType2Type1 |
                EntraMfaIntegrationPausedByType3Type1 | None | Unset): Who paused it: `customer`, you or your end user, or
                `staff`, our team. One our team paused is resumed only by them. Null unless it is paused.
            paused_reason (None | str | Unset): Why it was paused. Null unless it is paused.
            paused_at (datetime.datetime | None | Unset): When it was paused. Null unless it is paused.
            closed_at (datetime.datetime | None | Unset): When it was closed.
            last_request_at (datetime.datetime | None | Unset): When its token last asked for a code. Null if it never has.
            created_at (datetime.datetime | None | Unset):
            updated_at (datetime.datetime | None | Unset):
     """

    id: UUID
    end_user: None | str
    tenant_id: UUID
    name: str
    sender_kind: EntraMfaIntegrationSenderKind
    sender: None | str
    allowed_countries: list[str]
    monthly_cap: int | None
    status: EntraMfaIntegrationStatus
    has_token: bool
    paused_by: EntraMfaIntegrationPausedByType1 | EntraMfaIntegrationPausedByType2Type1 | EntraMfaIntegrationPausedByType3Type1 | None | Unset = UNSET
    paused_reason: None | str | Unset = UNSET
    paused_at: datetime.datetime | None | Unset = UNSET
    closed_at: datetime.datetime | None | Unset = UNSET
    last_request_at: datetime.datetime | None | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        end_user: None | str
        end_user = self.end_user

        tenant_id = str(self.tenant_id)

        name = self.name

        sender_kind: str = self.sender_kind

        sender: None | str
        sender = self.sender

        allowed_countries = self.allowed_countries



        monthly_cap: int | None
        monthly_cap = self.monthly_cap

        status: str = self.status

        has_token = self.has_token

        paused_by: None | str | Unset
        if isinstance(self.paused_by, Unset):
            paused_by = UNSET
        elif isinstance(self.paused_by, str):
            paused_by = self.paused_by
        elif isinstance(self.paused_by, str):
            paused_by = self.paused_by
        elif isinstance(self.paused_by, str):
            paused_by = self.paused_by
        else:
            paused_by = self.paused_by

        paused_reason: None | str | Unset
        if isinstance(self.paused_reason, Unset):
            paused_reason = UNSET
        else:
            paused_reason = self.paused_reason

        paused_at: None | str | Unset
        if isinstance(self.paused_at, Unset):
            paused_at = UNSET
        elif isinstance(self.paused_at, datetime.datetime):
            paused_at = self.paused_at.isoformat()
        else:
            paused_at = self.paused_at

        closed_at: None | str | Unset
        if isinstance(self.closed_at, Unset):
            closed_at = UNSET
        elif isinstance(self.closed_at, datetime.datetime):
            closed_at = self.closed_at.isoformat()
        else:
            closed_at = self.closed_at

        last_request_at: None | str | Unset
        if isinstance(self.last_request_at, Unset):
            last_request_at = UNSET
        elif isinstance(self.last_request_at, datetime.datetime):
            last_request_at = self.last_request_at.isoformat()
        else:
            last_request_at = self.last_request_at

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "endUser": end_user,
            "tenantId": tenant_id,
            "name": name,
            "senderKind": sender_kind,
            "sender": sender,
            "allowedCountries": allowed_countries,
            "monthlyCap": monthly_cap,
            "status": status,
            "hasToken": has_token,
        })
        if paused_by is not UNSET:
            field_dict["pausedBy"] = paused_by
        if paused_reason is not UNSET:
            field_dict["pausedReason"] = paused_reason
        if paused_at is not UNSET:
            field_dict["pausedAt"] = paused_at
        if closed_at is not UNSET:
            field_dict["closedAt"] = closed_at
        if last_request_at is not UNSET:
            field_dict["lastRequestAt"] = last_request_at
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        tenant_id = UUID(d.pop("tenantId"))




        name = d.pop("name")

        sender_kind = check_entra_mfa_integration_sender_kind(d.pop("senderKind"))




        def _parse_sender(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        sender = _parse_sender(d.pop("sender"))


        allowed_countries = cast(list[str], d.pop("allowedCountries"))


        def _parse_monthly_cap(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        monthly_cap = _parse_monthly_cap(d.pop("monthlyCap"))


        status = check_entra_mfa_integration_status(d.pop("status"))




        has_token = d.pop("hasToken")

        def _parse_paused_by(data: object) -> EntraMfaIntegrationPausedByType1 | EntraMfaIntegrationPausedByType2Type1 | EntraMfaIntegrationPausedByType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                paused_by_type_1 = check_entra_mfa_integration_paused_by_type_1(data)



                return paused_by_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                paused_by_type_2_type_1 = check_entra_mfa_integration_paused_by_type_2_type_1(data)



                return paused_by_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                paused_by_type_3_type_1 = check_entra_mfa_integration_paused_by_type_3_type_1(data)



                return paused_by_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EntraMfaIntegrationPausedByType1 | EntraMfaIntegrationPausedByType2Type1 | EntraMfaIntegrationPausedByType3Type1 | None | Unset, data)

        paused_by = _parse_paused_by(d.pop("pausedBy", UNSET))


        def _parse_paused_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        paused_reason = _parse_paused_reason(d.pop("pausedReason", UNSET))


        def _parse_paused_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                paused_at_type_0 = datetime.datetime.fromisoformat(data)



                return paused_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        paused_at = _parse_paused_at(d.pop("pausedAt", UNSET))


        def _parse_closed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                closed_at_type_0 = datetime.datetime.fromisoformat(data)



                return closed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        closed_at = _parse_closed_at(d.pop("closedAt", UNSET))


        def _parse_last_request_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_request_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_request_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_request_at = _parse_last_request_at(d.pop("lastRequestAt", UNSET))


        def _parse_created_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)



                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        created_at = _parse_created_at(d.pop("createdAt", UNSET))


        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))


        entra_mfa_integration = cls(
            id=id,
            end_user=end_user,
            tenant_id=tenant_id,
            name=name,
            sender_kind=sender_kind,
            sender=sender,
            allowed_countries=allowed_countries,
            monthly_cap=monthly_cap,
            status=status,
            has_token=has_token,
            paused_by=paused_by,
            paused_reason=paused_reason,
            paused_at=paused_at,
            closed_at=closed_at,
            last_request_at=last_request_at,
            created_at=created_at,
            updated_at=updated_at,
        )


        entra_mfa_integration.additional_properties = d
        return entra_mfa_integration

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
