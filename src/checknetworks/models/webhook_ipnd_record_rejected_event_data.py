from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_ipnd_record_rejected_event_data_status import check_webhook_ipnd_record_rejected_event_data_status
from ..models.webhook_ipnd_record_rejected_event_data_status import WebhookIpndRecordRejectedEventDataStatus
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.webhook_ipnd_record_rejected_event_data_errors_item import WebhookIpndRecordRejectedEventDataErrorsItem





T = TypeVar("T", bound="WebhookIpndRecordRejectedEventData")



@_attrs_define
class WebhookIpndRecordRejectedEventData:
    """ 
        Attributes:
            number (str): The number, E.164 without `+`. Example: 61299999999.
            emergency_address_id (None | UUID): The emergency address the refused record was built from.
            status (WebhookIpndRecordRejectedEventDataStatus): `rejected` means the IPND refused this number's record.
                `fileRejected` means it refused the whole file the record was in. The record is not at fault, and we send it
                again. The values match those on the number's `ipnd`.
            errors (list[WebhookIpndRecordRejectedEventDataErrorsItem]): The IPND's codes, each explained, as on the
                number's `ipnd.errors`.
     """

    number: str
    emergency_address_id: None | UUID
    status: WebhookIpndRecordRejectedEventDataStatus
    errors: list[WebhookIpndRecordRejectedEventDataErrorsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.webhook_ipnd_record_rejected_event_data_errors_item import WebhookIpndRecordRejectedEventDataErrorsItem # noqa: PLC0415
        number = self.number

        emergency_address_id: None | str
        if isinstance(self.emergency_address_id, UUID):
            emergency_address_id = str(self.emergency_address_id)
        else:
            emergency_address_id = self.emergency_address_id

        status: str = self.status

        errors = []
        for errors_item_data in self.errors:
            errors_item = errors_item_data.to_dict()
            errors.append(errors_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "number": number,
            "emergencyAddressId": emergency_address_id,
            "status": status,
            "errors": errors,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_ipnd_record_rejected_event_data_errors_item import WebhookIpndRecordRejectedEventDataErrorsItem # noqa: PLC0415
        d = dict(src_dict)
        number = d.pop("number")

        def _parse_emergency_address_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                emergency_address_id_type_0 = UUID(data)



                return emergency_address_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        emergency_address_id = _parse_emergency_address_id(d.pop("emergencyAddressId"))


        status = check_webhook_ipnd_record_rejected_event_data_status(d.pop("status"))




        errors = []
        _errors = d.pop("errors")
        for errors_item_data in (_errors):
            errors_item = WebhookIpndRecordRejectedEventDataErrorsItem.from_dict(errors_item_data)



            errors.append(errors_item)


        webhook_ipnd_record_rejected_event_data = cls(
            number=number,
            emergency_address_id=emergency_address_id,
            status=status,
            errors=errors,
        )


        webhook_ipnd_record_rejected_event_data.additional_properties = d
        return webhook_ipnd_record_rejected_event_data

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
