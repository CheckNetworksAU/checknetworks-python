from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_end_user_service_change_request_body_action import check_create_end_user_service_change_request_body_action
from ..models.create_end_user_service_change_request_body_action import CreateEndUserServiceChangeRequestBodyAction
from ..models.create_end_user_service_change_request_body_service_type_1 import check_create_end_user_service_change_request_body_service_type_1
from ..models.create_end_user_service_change_request_body_service_type_1 import CreateEndUserServiceChangeRequestBodyServiceType1
from ..models.create_end_user_service_change_request_body_service_type_2_type_1 import check_create_end_user_service_change_request_body_service_type_2_type_1
from ..models.create_end_user_service_change_request_body_service_type_2_type_1 import CreateEndUserServiceChangeRequestBodyServiceType2Type1
from ..models.create_end_user_service_change_request_body_service_type_3_type_1 import check_create_end_user_service_change_request_body_service_type_3_type_1
from ..models.create_end_user_service_change_request_body_service_type_3_type_1 import CreateEndUserServiceChangeRequestBodyServiceType3Type1
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="CreateEndUserServiceChangeRequestBody")



@_attrs_define
class CreateEndUserServiceChangeRequestBody:
    """ 
        Attributes:
            portal_user (str): The `id` of the login asking, from `GET /end-users/{endUser}/logins`. It must be an active
                login of this end user. Example: 9a1c5f3e-7b24-4d68-8e0f-2c6d4b9a7e15.
            action (CreateEndUserServiceChangeRequestBodyAction):
            new_address (None | str | Unset): Where the service moves to. Required for `move_address`.
            move_on (datetime.date | None | Unset): The day they move, today or later. Required for `move_address`.
            plan (None | str | Unset): Required for `change_plan`. The `sku` of one of the `plans` listed, or what they want
                in their own words when `plans` is null.
            service (CreateEndUserServiceChangeRequestBodyServiceType1 |
                CreateEndUserServiceChangeRequestBodyServiceType2Type1 | CreateEndUserServiceChangeRequestBodyServiceType3Type1
                | None | Unset): What they want to add. Required for `add_service`.
            address (None | str | Unset): For `add_service`, where the new service goes, if not the same address.
            last_day (datetime.date | None | Unset): For `cancel`, the last day they would like, today or later.
            reason (None | str | Unset): For `cancel`, why they are leaving.
            notes (None | str | Unset): Anything else, for every change but `cancel`.
     """

    portal_user: str
    action: CreateEndUserServiceChangeRequestBodyAction
    new_address: None | str | Unset = UNSET
    move_on: datetime.date | None | Unset = UNSET
    plan: None | str | Unset = UNSET
    service: CreateEndUserServiceChangeRequestBodyServiceType1 | CreateEndUserServiceChangeRequestBodyServiceType2Type1 | CreateEndUserServiceChangeRequestBodyServiceType3Type1 | None | Unset = UNSET
    address: None | str | Unset = UNSET
    last_day: datetime.date | None | Unset = UNSET
    reason: None | str | Unset = UNSET
    notes: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        portal_user = self.portal_user

        action: str = self.action

        new_address: None | str | Unset
        if isinstance(self.new_address, Unset):
            new_address = UNSET
        else:
            new_address = self.new_address

        move_on: None | str | Unset
        if isinstance(self.move_on, Unset):
            move_on = UNSET
        elif isinstance(self.move_on, datetime.date):
            move_on = self.move_on.isoformat()
        else:
            move_on = self.move_on

        plan: None | str | Unset
        if isinstance(self.plan, Unset):
            plan = UNSET
        else:
            plan = self.plan

        service: None | str | Unset
        if isinstance(self.service, Unset):
            service = UNSET
        elif isinstance(self.service, str):
            service = self.service
        elif isinstance(self.service, str):
            service = self.service
        elif isinstance(self.service, str):
            service = self.service
        else:
            service = self.service

        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        last_day: None | str | Unset
        if isinstance(self.last_day, Unset):
            last_day = UNSET
        elif isinstance(self.last_day, datetime.date):
            last_day = self.last_day.isoformat()
        else:
            last_day = self.last_day

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "portalUser": portal_user,
            "action": action,
        })
        if new_address is not UNSET:
            field_dict["newAddress"] = new_address
        if move_on is not UNSET:
            field_dict["moveOn"] = move_on
        if plan is not UNSET:
            field_dict["plan"] = plan
        if service is not UNSET:
            field_dict["service"] = service
        if address is not UNSET:
            field_dict["address"] = address
        if last_day is not UNSET:
            field_dict["lastDay"] = last_day
        if reason is not UNSET:
            field_dict["reason"] = reason
        if notes is not UNSET:
            field_dict["notes"] = notes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        portal_user = d.pop("portalUser")

        action = check_create_end_user_service_change_request_body_action(d.pop("action"))




        def _parse_new_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        new_address = _parse_new_address(d.pop("newAddress", UNSET))


        def _parse_move_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                move_on_type_0 = datetime.date.fromisoformat(data)



                return move_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        move_on = _parse_move_on(d.pop("moveOn", UNSET))


        def _parse_plan(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        plan = _parse_plan(d.pop("plan", UNSET))


        def _parse_service(data: object) -> CreateEndUserServiceChangeRequestBodyServiceType1 | CreateEndUserServiceChangeRequestBodyServiceType2Type1 | CreateEndUserServiceChangeRequestBodyServiceType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                service_type_1 = check_create_end_user_service_change_request_body_service_type_1(data)



                return service_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                service_type_2_type_1 = check_create_end_user_service_change_request_body_service_type_2_type_1(data)



                return service_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                service_type_3_type_1 = check_create_end_user_service_change_request_body_service_type_3_type_1(data)



                return service_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateEndUserServiceChangeRequestBodyServiceType1 | CreateEndUserServiceChangeRequestBodyServiceType2Type1 | CreateEndUserServiceChangeRequestBodyServiceType3Type1 | None | Unset, data)

        service = _parse_service(d.pop("service", UNSET))


        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))


        def _parse_last_day(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_day_type_0 = datetime.date.fromisoformat(data)



                return last_day_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        last_day = _parse_last_day(d.pop("lastDay", UNSET))


        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        create_end_user_service_change_request_body = cls(
            portal_user=portal_user,
            action=action,
            new_address=new_address,
            move_on=move_on,
            plan=plan,
            service=service,
            address=address,
            last_day=last_day,
            reason=reason,
            notes=notes,
        )


        create_end_user_service_change_request_body.additional_properties = d
        return create_end_user_service_change_request_body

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
