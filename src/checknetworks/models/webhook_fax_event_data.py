from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_fax_event_data_direction import check_webhook_fax_event_data_direction
from ..models.webhook_fax_event_data_direction import WebhookFaxEventDataDirection
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="WebhookFaxEventData")



@_attrs_define
class WebhookFaxEventData:
    """ 
        Attributes:
            fax_id (UUID): The fax's id, as `GET /fax/documents/{id}` reads it.
            direction (WebhookFaxEventDataDirection):
            number (None | str): Your number the fax was received on or sent from. Example: 61299999999.
            remote_number (None | str): The other party's number, when known. Example: 61288887777.
            pages (int):
            fax_plan_id (None | UUID): The fax plan a sent fax went out under, or the plan the receiving number is on. Null
                when there is none.
            external_ref (None | str): Your own `externalRef` on the plan in `faxPlanId`. Null when there is no plan, or the
                plan has none. Example: FAX-1042.
            status (str): `sent` or `failed` for a sent fax. For a received fax it is `delivered`, `emailed` or `failed`.
                `delivered` means we kept it for the portal. `failed` means we could not pass it on, and `failureReason` says
                why. Example: sent.
            failure_reason (None | str): Why it failed. Null otherwise.
            at (datetime.datetime): When the fax was received or sent.
     """

    fax_id: UUID
    direction: WebhookFaxEventDataDirection
    number: None | str
    remote_number: None | str
    pages: int
    fax_plan_id: None | UUID
    external_ref: None | str
    status: str
    failure_reason: None | str
    at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        fax_id = str(self.fax_id)

        direction: str = self.direction

        number: None | str
        number = self.number

        remote_number: None | str
        remote_number = self.remote_number

        pages = self.pages

        fax_plan_id: None | str
        if isinstance(self.fax_plan_id, UUID):
            fax_plan_id = str(self.fax_plan_id)
        else:
            fax_plan_id = self.fax_plan_id

        external_ref: None | str
        external_ref = self.external_ref

        status = self.status

        failure_reason: None | str
        failure_reason = self.failure_reason

        at = self.at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "faxId": fax_id,
            "direction": direction,
            "number": number,
            "remoteNumber": remote_number,
            "pages": pages,
            "faxPlanId": fax_plan_id,
            "externalRef": external_ref,
            "status": status,
            "failureReason": failure_reason,
            "at": at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        fax_id = UUID(d.pop("faxId"))




        direction = check_webhook_fax_event_data_direction(d.pop("direction"))




        def _parse_number(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        number = _parse_number(d.pop("number"))


        def _parse_remote_number(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        remote_number = _parse_remote_number(d.pop("remoteNumber"))


        pages = d.pop("pages")

        def _parse_fax_plan_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                fax_plan_id_type_0 = UUID(data)



                return fax_plan_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        fax_plan_id = _parse_fax_plan_id(d.pop("faxPlanId"))


        def _parse_external_ref(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_ref = _parse_external_ref(d.pop("externalRef"))


        status = d.pop("status")

        def _parse_failure_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        failure_reason = _parse_failure_reason(d.pop("failureReason"))


        at = datetime.datetime.fromisoformat(d.pop("at"))




        webhook_fax_event_data = cls(
            fax_id=fax_id,
            direction=direction,
            number=number,
            remote_number=remote_number,
            pages=pages,
            fax_plan_id=fax_plan_id,
            external_ref=external_ref,
            status=status,
            failure_reason=failure_reason,
            at=at,
        )


        webhook_fax_event_data.additional_properties = d
        return webhook_fax_event_data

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
