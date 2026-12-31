from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_fax_plan_event_data_kind import check_webhook_fax_plan_event_data_kind
from ..models.webhook_fax_plan_event_data_kind import WebhookFaxPlanEventDataKind
from ..models.webhook_fax_plan_event_data_status import check_webhook_fax_plan_event_data_status
from ..models.webhook_fax_plan_event_data_status import WebhookFaxPlanEventDataStatus
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.metadata import Metadata





T = TypeVar("T", bound="WebhookFaxPlanEventData")



@_attrs_define
class WebhookFaxPlanEventData:
    """ 
        Attributes:
            fax_plan_id (UUID): The plan's id, as `GET /fax/plans/{planId}` reads it. An endpoint filtered to services
                matches it in `serviceIds`.
            name (None | str): Your own name for the plan, as `GET /fax/plans/{planId}` reads it. Null when it has none.
                Example: Head office faxes.
            kind (WebhookFaxPlanEventDataKind):
            status (WebhookFaxPlanEventDataStatus): `open` on `fax.planOpened`, and `closed` on `fax.planClosed`.
            end_user (None | str): The number of the end user the plan is for, or null when it is your own. An endpoint
                filtered to that end user gets the event. Example: 100245.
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
            numbers (list[str]): The numbers on the plan, as E.164 digits. On `fax.planClosed`, the numbers it held just
                before it closed. They are off it now. Example: ['61299990001'].
            opened_on (datetime.date):
            closed_on (datetime.date | None): The day the plan closed. Null while it is open.
     """

    fax_plan_id: UUID
    name: None | str
    kind: WebhookFaxPlanEventDataKind
    status: WebhookFaxPlanEventDataStatus
    end_user: None | str
    external_ref: None | str
    metadata: Metadata
    numbers: list[str]
    opened_on: datetime.date
    closed_on: datetime.date | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        fax_plan_id = str(self.fax_plan_id)

        name: None | str
        name = self.name

        kind: str = self.kind

        status: str = self.status

        end_user: None | str
        end_user = self.end_user

        external_ref: None | str
        external_ref = self.external_ref

        metadata = self.metadata.to_dict()

        numbers = self.numbers



        opened_on = self.opened_on.isoformat()

        closed_on: None | str
        if isinstance(self.closed_on, datetime.date):
            closed_on = self.closed_on.isoformat()
        else:
            closed_on = self.closed_on


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "faxPlanId": fax_plan_id,
            "name": name,
            "kind": kind,
            "status": status,
            "endUser": end_user,
            "externalRef": external_ref,
            "metadata": metadata,
            "numbers": numbers,
            "openedOn": opened_on,
            "closedOn": closed_on,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        fax_plan_id = UUID(d.pop("faxPlanId"))




        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        kind = check_webhook_fax_plan_event_data_kind(d.pop("kind"))




        status = check_webhook_fax_plan_event_data_status(d.pop("status"))




        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        def _parse_external_ref(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_ref = _parse_external_ref(d.pop("externalRef"))


        metadata = Metadata.from_dict(d.pop("metadata"))




        numbers = cast(list[str], d.pop("numbers"))


        opened_on = datetime.date.fromisoformat(d.pop("openedOn"))




        def _parse_closed_on(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                closed_on_type_0 = datetime.date.fromisoformat(data)



                return closed_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        closed_on = _parse_closed_on(d.pop("closedOn"))


        webhook_fax_plan_event_data = cls(
            fax_plan_id=fax_plan_id,
            name=name,
            kind=kind,
            status=status,
            end_user=end_user,
            external_ref=external_ref,
            metadata=metadata,
            numbers=numbers,
            opened_on=opened_on,
            closed_on=closed_on,
        )


        webhook_fax_plan_event_data.additional_properties = d
        return webhook_fax_plan_event_data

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
