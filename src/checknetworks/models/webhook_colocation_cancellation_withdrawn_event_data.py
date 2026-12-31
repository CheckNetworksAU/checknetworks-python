from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.metadata import Metadata





T = TypeVar("T", bound="WebhookColocationCancellationWithdrawnEventData")



@_attrs_define
class WebhookColocationCancellationWithdrawnEventData:
    """ 
        Attributes:
            service_id (UUID): The service's id, as `GET /colocation/services/{id}` takes it.
            service_number (str): The service's number, as the portal and your invoices show it.
            external_ref (None | str): Your own reference for this object, such as your customer or job id. It saves you
                keeping a map from our ids to yours. It can be up to 64 letters, digits, `_`, `.` or `-`. It is unique on your
                account for each kind of object. Two trunks cannot share one, but a trunk and a ticket can, and so can a trunk
                and a VPN user. Trunks, residential lines, Teams Direct Routing services and Voice API applications count as one
                kind, so a trunk and a line cannot share one either. A port in takes one too, kept for the port. The list's
                `externalRef` filter matches it exactly. Set it on create or with PATCH, on create only for a port in, or on an
                SMS sender request when you ask for the sender. Send null to clear it. Null when none is set. Example:
                CUST-1042.
            metadata (Metadata): Your own key-value pairs on this object. You can set at most 20 keys. Each key can be up to
                40 letters, digits, `_`, `.` or `-`. Each value is text of up to 255 characters. We store them and send them
                back on reads and webhooks. We never act on them. A map you send replaces the one we hold. Send `{}` or null to
                clear it. An empty object when none is set. Example: {'costCentre': 'BNE-04', 'salesRep': 'jlee'}.
            end_user (None | str): The end user the service is for, by number, or null when it names none. Example: 100042.
            requested_at (datetime.datetime | None): When the withdrawn cancellation was asked for.
            withdrawn_at (datetime.datetime): When it was withdrawn.
     """

    service_id: UUID
    service_number: str
    external_ref: None | str
    metadata: Metadata
    end_user: None | str
    requested_at: datetime.datetime | None
    withdrawn_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        service_id = str(self.service_id)

        service_number = self.service_number

        external_ref: None | str
        external_ref = self.external_ref

        metadata = self.metadata.to_dict()

        end_user: None | str
        end_user = self.end_user

        requested_at: None | str
        if isinstance(self.requested_at, datetime.datetime):
            requested_at = self.requested_at.isoformat()
        else:
            requested_at = self.requested_at

        withdrawn_at = self.withdrawn_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceId": service_id,
            "serviceNumber": service_number,
            "externalRef": external_ref,
            "metadata": metadata,
            "endUser": end_user,
            "requestedAt": requested_at,
            "withdrawnAt": withdrawn_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        service_id = UUID(d.pop("serviceId"))




        service_number = d.pop("serviceNumber")

        def _parse_external_ref(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_ref = _parse_external_ref(d.pop("externalRef"))


        metadata = Metadata.from_dict(d.pop("metadata"))




        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        def _parse_requested_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                requested_at_type_0 = datetime.datetime.fromisoformat(data)



                return requested_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        requested_at = _parse_requested_at(d.pop("requestedAt"))


        withdrawn_at = datetime.datetime.fromisoformat(d.pop("withdrawnAt"))




        webhook_colocation_cancellation_withdrawn_event_data = cls(
            service_id=service_id,
            service_number=service_number,
            external_ref=external_ref,
            metadata=metadata,
            end_user=end_user,
            requested_at=requested_at,
            withdrawn_at=withdrawn_at,
        )


        webhook_colocation_cancellation_withdrawn_event_data.additional_properties = d
        return webhook_colocation_cancellation_withdrawn_event_data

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
