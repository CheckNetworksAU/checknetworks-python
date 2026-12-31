from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_voice_hold_event_data_hold_type import check_webhook_voice_hold_event_data_hold_type
from ..models.webhook_voice_hold_event_data_hold_type import WebhookVoiceHoldEventDataHoldType
from ..models.webhook_voice_hold_event_data_release_reason_type_1 import check_webhook_voice_hold_event_data_release_reason_type_1
from ..models.webhook_voice_hold_event_data_release_reason_type_1 import WebhookVoiceHoldEventDataReleaseReasonType1
from ..models.webhook_voice_hold_event_data_release_reason_type_2_type_1 import check_webhook_voice_hold_event_data_release_reason_type_2_type_1
from ..models.webhook_voice_hold_event_data_release_reason_type_2_type_1 import WebhookVoiceHoldEventDataReleaseReasonType2Type1
from ..models.webhook_voice_hold_event_data_release_reason_type_3_type_1 import check_webhook_voice_hold_event_data_release_reason_type_3_type_1
from ..models.webhook_voice_hold_event_data_release_reason_type_3_type_1 import WebhookVoiceHoldEventDataReleaseReasonType3Type1
from ..models.webhook_voice_hold_event_data_service_type_type_1 import check_webhook_voice_hold_event_data_service_type_type_1
from ..models.webhook_voice_hold_event_data_service_type_type_1 import WebhookVoiceHoldEventDataServiceTypeType1
from ..models.webhook_voice_hold_event_data_service_type_type_2_type_1 import check_webhook_voice_hold_event_data_service_type_type_2_type_1
from ..models.webhook_voice_hold_event_data_service_type_type_2_type_1 import WebhookVoiceHoldEventDataServiceTypeType2Type1
from ..models.webhook_voice_hold_event_data_service_type_type_3_type_1 import check_webhook_voice_hold_event_data_service_type_type_3_type_1
from ..models.webhook_voice_hold_event_data_service_type_type_3_type_1 import WebhookVoiceHoldEventDataServiceTypeType3Type1
from ..models.webhook_voice_hold_event_data_unit_type_1 import check_webhook_voice_hold_event_data_unit_type_1
from ..models.webhook_voice_hold_event_data_unit_type_1 import WebhookVoiceHoldEventDataUnitType1
from ..models.webhook_voice_hold_event_data_unit_type_2_type_1 import check_webhook_voice_hold_event_data_unit_type_2_type_1
from ..models.webhook_voice_hold_event_data_unit_type_2_type_1 import WebhookVoiceHoldEventDataUnitType2Type1
from ..models.webhook_voice_hold_event_data_unit_type_3_type_1 import check_webhook_voice_hold_event_data_unit_type_3_type_1
from ..models.webhook_voice_hold_event_data_unit_type_3_type_1 import WebhookVoiceHoldEventDataUnitType3Type1
from typing import cast
import datetime






T = TypeVar("T", bound="WebhookVoiceHoldEventData")



@_attrs_define
class WebhookVoiceHoldEventData:
    """ 
        Attributes:
            hold_type (WebhookVoiceHoldEventDataHoldType): `spendVelocity` and `callingPattern` pause the account's new
                outbound calls until we release the hold. `accountSecurity` does the same when someone else may have access to
                the account, until we have called a contact you have on file. `internationalCap` refuses one trunk's
                international calls until we release it. `dailySpendCap` refuses one trunk's outbound calls, all but 000 and
                1800, until midnight Brisbane time or until you release it or raise the cap. `internationalDailySpendCap` does
                the same for one trunk's international calls alone.
            service_type (None | WebhookVoiceHoldEventDataServiceTypeType1 | WebhookVoiceHoldEventDataServiceTypeType2Type1
                | WebhookVoiceHoldEventDataServiceTypeType3Type1): `voice` for a trunk's hold. Null for an account hold.
            service_id (None | str): The trunk's `sipUsername`. Null for an account hold. Example: trunk123456.
            unit (None | WebhookVoiceHoldEventDataUnitType1 | WebhookVoiceHoldEventDataUnitType2Type1 |
                WebhookVoiceHoldEventDataUnitType3Type1): What `threshold` and `measured` count. It is international minutes, or
                dollars ex GST. Null for an account hold, and both figures are null too.
            threshold (None | str): The cap the hold tripped at, as a string in `unit`. Example: 50.00.
            measured (None | str): What the trunk had used when the hold tripped, in `unit`. Example: 50.12.
            window_seconds (int | None): The rolling window the figure was measured over. Null for a daily cap, which is
                measured since midnight Brisbane time, and for `accountSecurity`, which measures nothing.
            tripped_at (datetime.datetime | None):
            releases_at (datetime.datetime | None): When a `dailySpendCap` or `internationalDailySpendCap` hold lifts by
                itself. Null for the others, which we release.
            released_at (datetime.datetime | None): When the hold lifted, on `voice.hold.released`.
            release_reason (None | WebhookVoiceHoldEventDataReleaseReasonType1 |
                WebhookVoiceHoldEventDataReleaseReasonType2Type1 | WebhookVoiceHoldEventDataReleaseReasonType3Type1): On
                `voice.hold.released`. `released` means we or you released it. `cap_raised` means you raised the daily cap above
                today's spend. `midnight` means a daily cap hold lifted by itself.
     """

    hold_type: WebhookVoiceHoldEventDataHoldType
    service_type: None | WebhookVoiceHoldEventDataServiceTypeType1 | WebhookVoiceHoldEventDataServiceTypeType2Type1 | WebhookVoiceHoldEventDataServiceTypeType3Type1
    service_id: None | str
    unit: None | WebhookVoiceHoldEventDataUnitType1 | WebhookVoiceHoldEventDataUnitType2Type1 | WebhookVoiceHoldEventDataUnitType3Type1
    threshold: None | str
    measured: None | str
    window_seconds: int | None
    tripped_at: datetime.datetime | None
    releases_at: datetime.datetime | None
    released_at: datetime.datetime | None
    release_reason: None | WebhookVoiceHoldEventDataReleaseReasonType1 | WebhookVoiceHoldEventDataReleaseReasonType2Type1 | WebhookVoiceHoldEventDataReleaseReasonType3Type1
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        hold_type: str = self.hold_type

        service_type: None | str
        if isinstance(self.service_type, str):
            service_type = self.service_type
        elif isinstance(self.service_type, str):
            service_type = self.service_type
        elif isinstance(self.service_type, str):
            service_type = self.service_type
        else:
            service_type = self.service_type

        service_id: None | str
        service_id = self.service_id

        unit: None | str
        if isinstance(self.unit, str):
            unit = self.unit
        elif isinstance(self.unit, str):
            unit = self.unit
        elif isinstance(self.unit, str):
            unit = self.unit
        else:
            unit = self.unit

        threshold: None | str
        threshold = self.threshold

        measured: None | str
        measured = self.measured

        window_seconds: int | None
        window_seconds = self.window_seconds

        tripped_at: None | str
        if isinstance(self.tripped_at, datetime.datetime):
            tripped_at = self.tripped_at.isoformat()
        else:
            tripped_at = self.tripped_at

        releases_at: None | str
        if isinstance(self.releases_at, datetime.datetime):
            releases_at = self.releases_at.isoformat()
        else:
            releases_at = self.releases_at

        released_at: None | str
        if isinstance(self.released_at, datetime.datetime):
            released_at = self.released_at.isoformat()
        else:
            released_at = self.released_at

        release_reason: None | str
        if isinstance(self.release_reason, str):
            release_reason = self.release_reason
        elif isinstance(self.release_reason, str):
            release_reason = self.release_reason
        elif isinstance(self.release_reason, str):
            release_reason = self.release_reason
        else:
            release_reason = self.release_reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "holdType": hold_type,
            "serviceType": service_type,
            "serviceId": service_id,
            "unit": unit,
            "threshold": threshold,
            "measured": measured,
            "windowSeconds": window_seconds,
            "trippedAt": tripped_at,
            "releasesAt": releases_at,
            "releasedAt": released_at,
            "releaseReason": release_reason,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        hold_type = check_webhook_voice_hold_event_data_hold_type(d.pop("holdType"))




        def _parse_service_type(data: object) -> None | WebhookVoiceHoldEventDataServiceTypeType1 | WebhookVoiceHoldEventDataServiceTypeType2Type1 | WebhookVoiceHoldEventDataServiceTypeType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                service_type_type_1 = check_webhook_voice_hold_event_data_service_type_type_1(data)



                return service_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                service_type_type_2_type_1 = check_webhook_voice_hold_event_data_service_type_type_2_type_1(data)



                return service_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                service_type_type_3_type_1 = check_webhook_voice_hold_event_data_service_type_type_3_type_1(data)



                return service_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | WebhookVoiceHoldEventDataServiceTypeType1 | WebhookVoiceHoldEventDataServiceTypeType2Type1 | WebhookVoiceHoldEventDataServiceTypeType3Type1, data)

        service_type = _parse_service_type(d.pop("serviceType"))


        def _parse_service_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        service_id = _parse_service_id(d.pop("serviceId"))


        def _parse_unit(data: object) -> None | WebhookVoiceHoldEventDataUnitType1 | WebhookVoiceHoldEventDataUnitType2Type1 | WebhookVoiceHoldEventDataUnitType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                unit_type_1 = check_webhook_voice_hold_event_data_unit_type_1(data)



                return unit_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                unit_type_2_type_1 = check_webhook_voice_hold_event_data_unit_type_2_type_1(data)



                return unit_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                unit_type_3_type_1 = check_webhook_voice_hold_event_data_unit_type_3_type_1(data)



                return unit_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | WebhookVoiceHoldEventDataUnitType1 | WebhookVoiceHoldEventDataUnitType2Type1 | WebhookVoiceHoldEventDataUnitType3Type1, data)

        unit = _parse_unit(d.pop("unit"))


        def _parse_threshold(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        threshold = _parse_threshold(d.pop("threshold"))


        def _parse_measured(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        measured = _parse_measured(d.pop("measured"))


        def _parse_window_seconds(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        window_seconds = _parse_window_seconds(d.pop("windowSeconds"))


        def _parse_tripped_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                tripped_at_type_0 = datetime.datetime.fromisoformat(data)



                return tripped_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        tripped_at = _parse_tripped_at(d.pop("trippedAt"))


        def _parse_releases_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                releases_at_type_0 = datetime.datetime.fromisoformat(data)



                return releases_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        releases_at = _parse_releases_at(d.pop("releasesAt"))


        def _parse_released_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                released_at_type_0 = datetime.datetime.fromisoformat(data)



                return released_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        released_at = _parse_released_at(d.pop("releasedAt"))


        def _parse_release_reason(data: object) -> None | WebhookVoiceHoldEventDataReleaseReasonType1 | WebhookVoiceHoldEventDataReleaseReasonType2Type1 | WebhookVoiceHoldEventDataReleaseReasonType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                release_reason_type_1 = check_webhook_voice_hold_event_data_release_reason_type_1(data)



                return release_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                release_reason_type_2_type_1 = check_webhook_voice_hold_event_data_release_reason_type_2_type_1(data)



                return release_reason_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                release_reason_type_3_type_1 = check_webhook_voice_hold_event_data_release_reason_type_3_type_1(data)



                return release_reason_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | WebhookVoiceHoldEventDataReleaseReasonType1 | WebhookVoiceHoldEventDataReleaseReasonType2Type1 | WebhookVoiceHoldEventDataReleaseReasonType3Type1, data)

        release_reason = _parse_release_reason(d.pop("releaseReason"))


        webhook_voice_hold_event_data = cls(
            hold_type=hold_type,
            service_type=service_type,
            service_id=service_id,
            unit=unit,
            threshold=threshold,
            measured=measured,
            window_seconds=window_seconds,
            tripped_at=tripped_at,
            releases_at=releases_at,
            released_at=released_at,
            release_reason=release_reason,
        )


        webhook_voice_hold_event_data.additional_properties = d
        return webhook_voice_hold_event_data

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
