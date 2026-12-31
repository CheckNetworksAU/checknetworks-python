from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_colocation_cancellation_event_data_currency_type_1 import check_webhook_colocation_cancellation_event_data_currency_type_1
from ..models.webhook_colocation_cancellation_event_data_currency_type_1 import WebhookColocationCancellationEventDataCurrencyType1
from ..models.webhook_colocation_cancellation_event_data_currency_type_2_type_1 import check_webhook_colocation_cancellation_event_data_currency_type_2_type_1
from ..models.webhook_colocation_cancellation_event_data_currency_type_2_type_1 import WebhookColocationCancellationEventDataCurrencyType2Type1
from ..models.webhook_colocation_cancellation_event_data_currency_type_3_type_1 import check_webhook_colocation_cancellation_event_data_currency_type_3_type_1
from ..models.webhook_colocation_cancellation_event_data_currency_type_3_type_1 import WebhookColocationCancellationEventDataCurrencyType3Type1
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.metadata import Metadata





T = TypeVar("T", bound="WebhookColocationCancellationEventData")



@_attrs_define
class WebhookColocationCancellationEventData:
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
            requested_at (datetime.datetime | None): When the cancellation was asked for.
            charge_ex_gst (None | str): The early termination charge quoted when you asked, ex GST, in dollars. Null when
                none applied. We raise it when we decommission the service, for the term left on that day. Example: 300.00.
            charge_gst (None | str): The GST on the charge, in dollars. Null when none applied. Example: 30.00.
            charge_inc_gst (None | str): The charge including GST, in dollars. Null when none applied. Example: 330.00.
            currency (None | WebhookColocationCancellationEventDataCurrencyType1 |
                WebhookColocationCancellationEventDataCurrencyType2Type1 |
                WebhookColocationCancellationEventDataCurrencyType3Type1): AUD when a charge applied, else null.
            contract_ends_on (datetime.date | None): The day the service's contract ends. Null when no charge applied.
     """

    service_id: UUID
    service_number: str
    external_ref: None | str
    metadata: Metadata
    end_user: None | str
    requested_at: datetime.datetime | None
    charge_ex_gst: None | str
    charge_gst: None | str
    charge_inc_gst: None | str
    currency: None | WebhookColocationCancellationEventDataCurrencyType1 | WebhookColocationCancellationEventDataCurrencyType2Type1 | WebhookColocationCancellationEventDataCurrencyType3Type1
    contract_ends_on: datetime.date | None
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

        charge_ex_gst: None | str
        charge_ex_gst = self.charge_ex_gst

        charge_gst: None | str
        charge_gst = self.charge_gst

        charge_inc_gst: None | str
        charge_inc_gst = self.charge_inc_gst

        currency: None | str
        if isinstance(self.currency, str):
            currency = self.currency
        elif isinstance(self.currency, str):
            currency = self.currency
        elif isinstance(self.currency, str):
            currency = self.currency
        else:
            currency = self.currency

        contract_ends_on: None | str
        if isinstance(self.contract_ends_on, datetime.date):
            contract_ends_on = self.contract_ends_on.isoformat()
        else:
            contract_ends_on = self.contract_ends_on


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceId": service_id,
            "serviceNumber": service_number,
            "externalRef": external_ref,
            "metadata": metadata,
            "endUser": end_user,
            "requestedAt": requested_at,
            "chargeExGst": charge_ex_gst,
            "chargeGst": charge_gst,
            "chargeIncGst": charge_inc_gst,
            "currency": currency,
            "contractEndsOn": contract_ends_on,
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


        def _parse_charge_ex_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        charge_ex_gst = _parse_charge_ex_gst(d.pop("chargeExGst"))


        def _parse_charge_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        charge_gst = _parse_charge_gst(d.pop("chargeGst"))


        def _parse_charge_inc_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        charge_inc_gst = _parse_charge_inc_gst(d.pop("chargeIncGst"))


        def _parse_currency(data: object) -> None | WebhookColocationCancellationEventDataCurrencyType1 | WebhookColocationCancellationEventDataCurrencyType2Type1 | WebhookColocationCancellationEventDataCurrencyType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                currency_type_1 = check_webhook_colocation_cancellation_event_data_currency_type_1(data)



                return currency_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                currency_type_2_type_1 = check_webhook_colocation_cancellation_event_data_currency_type_2_type_1(data)



                return currency_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                currency_type_3_type_1 = check_webhook_colocation_cancellation_event_data_currency_type_3_type_1(data)



                return currency_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | WebhookColocationCancellationEventDataCurrencyType1 | WebhookColocationCancellationEventDataCurrencyType2Type1 | WebhookColocationCancellationEventDataCurrencyType3Type1, data)

        currency = _parse_currency(d.pop("currency"))


        def _parse_contract_ends_on(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contract_ends_on_type_0 = datetime.date.fromisoformat(data)



                return contract_ends_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        contract_ends_on = _parse_contract_ends_on(d.pop("contractEndsOn"))


        webhook_colocation_cancellation_event_data = cls(
            service_id=service_id,
            service_number=service_number,
            external_ref=external_ref,
            metadata=metadata,
            end_user=end_user,
            requested_at=requested_at,
            charge_ex_gst=charge_ex_gst,
            charge_gst=charge_gst,
            charge_inc_gst=charge_inc_gst,
            currency=currency,
            contract_ends_on=contract_ends_on,
        )


        webhook_colocation_cancellation_event_data.additional_properties = d
        return webhook_colocation_cancellation_event_data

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
