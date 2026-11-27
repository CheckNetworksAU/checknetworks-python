from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_sms_history_response_200_results_item_direction import check_get_sms_history_response_200_results_item_direction
from ..models.get_sms_history_response_200_results_item_direction import GetSmsHistoryResponse200ResultsItemDirection
from ..models.get_sms_history_response_200_results_item_status import check_get_sms_history_response_200_results_item_status
from ..models.get_sms_history_response_200_results_item_status import GetSmsHistoryResponse200ResultsItemStatus
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="GetSmsHistoryResponse200ResultsItem")



@_attrs_define
class GetSmsHistoryResponse200ResultsItem:
    """ 
        Attributes:
            id (str | Unset): Unique message ID.
            direction (GetSmsHistoryResponse200ResultsItemDirection | Unset):
            from_ (str | Unset): Sender number in E.164 format.
            to (str | Unset): Recipient number in E.164 format.
            message (str | Unset): The message body.
            status (GetSmsHistoryResponse200ResultsItemStatus | Unset): `delivered` and `failed` are final. `pending` means
                the message may still move — queued, awaiting a delivery receipt, or held for review; `statusReason` says which.
            status_reason (str | Unset): Present only where the status alone is ambiguous — most usefully to tell a message
                held for review before sending from one merely in flight. Example: Held for review before sending..
            sent_at (datetime.datetime | Unset):
            created_at (datetime.datetime | None | Unset): When the message was recorded, in UTC.
            updated_at (datetime.datetime | None | Unset): When the message last changed (its status), in UTC.
     """

    id: str | Unset = UNSET
    direction: GetSmsHistoryResponse200ResultsItemDirection | Unset = UNSET
    from_: str | Unset = UNSET
    to: str | Unset = UNSET
    message: str | Unset = UNSET
    status: GetSmsHistoryResponse200ResultsItemStatus | Unset = UNSET
    status_reason: str | Unset = UNSET
    sent_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        direction: str | Unset = UNSET
        if not isinstance(self.direction, Unset):
            direction = self.direction


        from_ = self.from_

        to = self.to

        message = self.message

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        status_reason = self.status_reason

        sent_at: str | Unset = UNSET
        if not isinstance(self.sent_at, Unset):
            sent_at = self.sent_at.isoformat()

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
        })
        if id is not UNSET:
            field_dict["id"] = id
        if direction is not UNSET:
            field_dict["direction"] = direction
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if message is not UNSET:
            field_dict["message"] = message
        if status is not UNSET:
            field_dict["status"] = status
        if status_reason is not UNSET:
            field_dict["statusReason"] = status_reason
        if sent_at is not UNSET:
            field_dict["sentAt"] = sent_at
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _direction = d.pop("direction", UNSET)
        direction: GetSmsHistoryResponse200ResultsItemDirection | Unset
        if isinstance(_direction,  Unset):
            direction = UNSET
        else:
            direction = check_get_sms_history_response_200_results_item_direction(_direction)




        from_ = d.pop("from", UNSET)

        to = d.pop("to", UNSET)

        message = d.pop("message", UNSET)

        _status = d.pop("status", UNSET)
        status: GetSmsHistoryResponse200ResultsItemStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_get_sms_history_response_200_results_item_status(_status)




        status_reason = d.pop("statusReason", UNSET)

        _sent_at = d.pop("sentAt", UNSET)
        sent_at: datetime.datetime | Unset
        if isinstance(_sent_at,  Unset):
            sent_at = UNSET
        else:
            sent_at = datetime.datetime.fromisoformat(_sent_at)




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


        get_sms_history_response_200_results_item = cls(
            id=id,
            direction=direction,
            from_=from_,
            to=to,
            message=message,
            status=status,
            status_reason=status_reason,
            sent_at=sent_at,
            created_at=created_at,
            updated_at=updated_at,
        )


        get_sms_history_response_200_results_item.additional_properties = d
        return get_sms_history_response_200_results_item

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
