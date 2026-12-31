from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_end_user_event_data_reason_type import check_webhook_end_user_event_data_reason_type
from ..models.webhook_end_user_event_data_reason_type import WebhookEndUserEventDataReasonType
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="WebhookEndUserEventData")



@_attrs_define
class WebhookEndUserEventData:
    """ 
        Attributes:
            end_user_id (str): The end user's number. Example: 500001.
            changed_at (datetime.datetime):
            full (bool): Always `false`. The event is a pointer; read the end user for its details.
            details_withheld (bool): `true` when the end user is under a safety flag and contact details are withheld.
            reference (None | str | Unset): Your own reference for the end user, or null when it has none or it is withheld.
                Example: CRM-1042.
            changed_fields (list[str] | Unset): On `endUser.updated`, the names of the fields that changed, such as `name`
                or `billingEmail`. The values are not sent. Example: ['name', 'billingEmail'].
            reason_type (WebhookEndUserEventDataReasonType | Unset): On `endUser.suspended` only, why the end user was
                suspended: `nonPayment`, `fraudOrCreditRisk` or `other`, as the suspension gave it, or `unwelcomeCommunications`
                when you suspended them from an unwelcome communications case. A suspension we place, or one made without a
                type, is `other`. Example: nonPayment.
     """

    end_user_id: str
    changed_at: datetime.datetime
    full: bool
    details_withheld: bool
    reference: None | str | Unset = UNSET
    changed_fields: list[str] | Unset = UNSET
    reason_type: WebhookEndUserEventDataReasonType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        end_user_id = self.end_user_id

        changed_at = self.changed_at.isoformat()

        full = self.full

        details_withheld = self.details_withheld

        reference: None | str | Unset
        if isinstance(self.reference, Unset):
            reference = UNSET
        else:
            reference = self.reference

        changed_fields: list[str] | Unset = UNSET
        if not isinstance(self.changed_fields, Unset):
            changed_fields = self.changed_fields



        reason_type: str | Unset = UNSET
        if not isinstance(self.reason_type, Unset):
            reason_type = self.reason_type



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "endUserId": end_user_id,
            "changedAt": changed_at,
            "full": full,
            "detailsWithheld": details_withheld,
        })
        if reference is not UNSET:
            field_dict["reference"] = reference
        if changed_fields is not UNSET:
            field_dict["changedFields"] = changed_fields
        if reason_type is not UNSET:
            field_dict["reasonType"] = reason_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        end_user_id = d.pop("endUserId")

        changed_at = datetime.datetime.fromisoformat(d.pop("changedAt"))




        full = d.pop("full")

        details_withheld = d.pop("detailsWithheld")

        def _parse_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reference = _parse_reference(d.pop("reference", UNSET))


        changed_fields = cast(list[str], d.pop("changedFields", UNSET))


        _reason_type = d.pop("reasonType", UNSET)
        reason_type: WebhookEndUserEventDataReasonType | Unset
        if isinstance(_reason_type,  Unset):
            reason_type = UNSET
        else:
            reason_type = check_webhook_end_user_event_data_reason_type(_reason_type)




        webhook_end_user_event_data = cls(
            end_user_id=end_user_id,
            changed_at=changed_at,
            full=full,
            details_withheld=details_withheld,
            reference=reference,
            changed_fields=changed_fields,
            reason_type=reason_type,
        )


        webhook_end_user_event_data.additional_properties = d
        return webhook_end_user_event_data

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
