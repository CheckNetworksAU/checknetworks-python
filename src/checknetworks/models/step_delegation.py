from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.step_delegation_action import check_step_delegation_action
from ..models.step_delegation_action import StepDelegationAction
from ..models.step_delegation_status import check_step_delegation_status
from ..models.step_delegation_status import StepDelegationStatus
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.step_delegation_created_by import StepDelegationCreatedBy





T = TypeVar("T", bound="StepDelegation")



@_attrs_define
class StepDelegation:
    """ One step of a port or a data order handed to a named person by a one-use emailed link. We never return the link or
    the email code. Only the person they were sent to can use them.

        Attributes:
            delegation_id (UUID):  Example: 9a7b6c5d-4e3f-4a2b-9c1d-0e8f7a6b5c4d.
            action (StepDelegationAction): The one step the link allows. With `confirmPort`, the mobile number's holder
                enters the verification code texted to it, on a mobile port-in waiting for it (`ppv_sent`). With
                `pickAppointment`, someone at the site picks the install time, on a data order with no appointment yet. With
                `confirmAuthority`, the fixed-line number's holder confirms the Porting Authority with their name and position,
                on a port waiting for it (`awaiting_authority`).
            port_reference (None | str): The port, for `confirmPort` and `confirmAuthority`. Null otherwise. Example:
                LNP-7K2M9Q.
            order_id (None | str): The data order, for `pickAppointment`. Null otherwise.
            name (str): The person's name, as you gave it. Example: Sam Taylor.
            email (str): Where the link and the code went. Example: sam@example.com.
            status (StepDelegationStatus): `sent` means the link works. `used` means the person did the step, and the link
                no longer works. `cancelled` means you cancelled it. `expired` means 7 days passed unused. Resend it for a new
                link.
            created_by (StepDelegationCreatedBy):
            sent_at (datetime.datetime): When the current link was sent, which is the last resend.
            expires_at (datetime.datetime): When the current link stops working, 7 days after it was sent.
            resend_count (int): How many times the link was sent again.
            code_passed_at (datetime.datetime | None): When the person last passed the email code on the current link.
            used_at (datetime.datetime | None):
            cancelled_at (datetime.datetime | None):
            created_at (datetime.datetime):
     """

    delegation_id: UUID
    action: StepDelegationAction
    port_reference: None | str
    order_id: None | str
    name: str
    email: str
    status: StepDelegationStatus
    created_by: StepDelegationCreatedBy
    sent_at: datetime.datetime
    expires_at: datetime.datetime
    resend_count: int
    code_passed_at: datetime.datetime | None
    used_at: datetime.datetime | None
    cancelled_at: datetime.datetime | None
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.step_delegation_created_by import StepDelegationCreatedBy # noqa: PLC0415
        delegation_id = str(self.delegation_id)

        action: str = self.action

        port_reference: None | str
        port_reference = self.port_reference

        order_id: None | str
        order_id = self.order_id

        name = self.name

        email = self.email

        status: str = self.status

        created_by = self.created_by.to_dict()

        sent_at = self.sent_at.isoformat()

        expires_at = self.expires_at.isoformat()

        resend_count = self.resend_count

        code_passed_at: None | str
        if isinstance(self.code_passed_at, datetime.datetime):
            code_passed_at = self.code_passed_at.isoformat()
        else:
            code_passed_at = self.code_passed_at

        used_at: None | str
        if isinstance(self.used_at, datetime.datetime):
            used_at = self.used_at.isoformat()
        else:
            used_at = self.used_at

        cancelled_at: None | str
        if isinstance(self.cancelled_at, datetime.datetime):
            cancelled_at = self.cancelled_at.isoformat()
        else:
            cancelled_at = self.cancelled_at

        created_at = self.created_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "delegationId": delegation_id,
            "action": action,
            "portReference": port_reference,
            "orderId": order_id,
            "name": name,
            "email": email,
            "status": status,
            "createdBy": created_by,
            "sentAt": sent_at,
            "expiresAt": expires_at,
            "resendCount": resend_count,
            "codePassedAt": code_passed_at,
            "usedAt": used_at,
            "cancelledAt": cancelled_at,
            "createdAt": created_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.step_delegation_created_by import StepDelegationCreatedBy # noqa: PLC0415
        d = dict(src_dict)
        delegation_id = UUID(d.pop("delegationId"))




        action = check_step_delegation_action(d.pop("action"))




        def _parse_port_reference(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        port_reference = _parse_port_reference(d.pop("portReference"))


        def _parse_order_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        order_id = _parse_order_id(d.pop("orderId"))


        name = d.pop("name")

        email = d.pop("email")

        status = check_step_delegation_status(d.pop("status"))




        created_by = StepDelegationCreatedBy.from_dict(d.pop("createdBy"))




        sent_at = datetime.datetime.fromisoformat(d.pop("sentAt"))




        expires_at = datetime.datetime.fromisoformat(d.pop("expiresAt"))




        resend_count = d.pop("resendCount")

        def _parse_code_passed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                code_passed_at_type_0 = datetime.datetime.fromisoformat(data)



                return code_passed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        code_passed_at = _parse_code_passed_at(d.pop("codePassedAt"))


        def _parse_used_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                used_at_type_0 = datetime.datetime.fromisoformat(data)



                return used_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        used_at = _parse_used_at(d.pop("usedAt"))


        def _parse_cancelled_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cancelled_at_type_0 = datetime.datetime.fromisoformat(data)



                return cancelled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        cancelled_at = _parse_cancelled_at(d.pop("cancelledAt"))


        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        step_delegation = cls(
            delegation_id=delegation_id,
            action=action,
            port_reference=port_reference,
            order_id=order_id,
            name=name,
            email=email,
            status=status,
            created_by=created_by,
            sent_at=sent_at,
            expires_at=expires_at,
            resend_count=resend_count,
            code_passed_at=code_passed_at,
            used_at=used_at,
            cancelled_at=cancelled_at,
            created_at=created_at,
        )


        step_delegation.additional_properties = d
        return step_delegation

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
