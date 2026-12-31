from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_settings_added_services_type_1 import check_end_user_settings_added_services_type_1
from ..models.end_user_settings_added_services_type_1 import EndUserSettingsAddedServicesType1
from ..models.end_user_settings_added_services_type_2_type_1 import check_end_user_settings_added_services_type_2_type_1
from ..models.end_user_settings_added_services_type_2_type_1 import EndUserSettingsAddedServicesType2Type1
from ..models.end_user_settings_added_services_type_3_type_1 import check_end_user_settings_added_services_type_3_type_1
from ..models.end_user_settings_added_services_type_3_type_1 import EndUserSettingsAddedServicesType3Type1
from typing import cast

if TYPE_CHECKING:
  from ..models.end_user_settings_pending_billing_day_type_0 import EndUserSettingsPendingBillingDayType0





T = TypeVar("T", bound="EndUserSettings")



@_attrs_define
class EndUserSettings:
    """ An end user's own defaults for the calls to their lines, whether they get billing texts, whether you bill them
    through the platform, and the day they are billed on.

        Attributes:
            block_international_inbound (bool): Block calls from overseas numbers to their lines, by default.
            allow_nz_inbound (bool): While international calls are blocked, still let New Zealand (+64) callers through.
            billing_sms (bool): Whether they get the billing texts you have switched on. These are
                payment reminders, final notices, receipts and failed automatic
                payments. False when they asked you to stop them. Their billing emails
                still go.
            is_billed (bool): Whether you bill them through the platform. False for an end user you
                bill some other way. They get no bill from it, and their services need
                no retail price. What we bill you does not change. Every end user
                starts billed.
            allow_api_keys (bool): Whether API keys limited to this end user work. You make those keys
                under API Keys in the portal. False refuses every call they make. Every
                end user starts with it off.
            billing_day (int | None): The day of the month they are billed on now. Null until their first
                service or charge sets it.
                 Example: 1.
            pending_billing_day (EndUserSettingsPendingBillingDayType0 | None): A move to another day that waits for their
                next bill. Null when there is none.
            added_services (EndUserSettingsAddedServicesType1 | EndUserSettingsAddedServicesType2Type1 |
                EndUserSettingsAddedServicesType3Type1 | None): When they are charged for a service added between two bills.
                `next_bill` adds its days to their next bill. `at_once` sends a bill
                for them straight away. Null uses your default, `addedServices` on
                `/retail/settings`.
     """

    block_international_inbound: bool
    allow_nz_inbound: bool
    billing_sms: bool
    is_billed: bool
    allow_api_keys: bool
    billing_day: int | None
    pending_billing_day: EndUserSettingsPendingBillingDayType0 | None
    added_services: EndUserSettingsAddedServicesType1 | EndUserSettingsAddedServicesType2Type1 | EndUserSettingsAddedServicesType3Type1 | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.end_user_settings_pending_billing_day_type_0 import EndUserSettingsPendingBillingDayType0 # noqa: PLC0415
        block_international_inbound = self.block_international_inbound

        allow_nz_inbound = self.allow_nz_inbound

        billing_sms = self.billing_sms

        is_billed = self.is_billed

        allow_api_keys = self.allow_api_keys

        billing_day: int | None
        billing_day = self.billing_day

        pending_billing_day: dict[str, Any] | None
        if isinstance(self.pending_billing_day, EndUserSettingsPendingBillingDayType0):
            pending_billing_day = self.pending_billing_day.to_dict()
        else:
            pending_billing_day = self.pending_billing_day

        added_services: None | str
        if isinstance(self.added_services, str):
            added_services = self.added_services
        elif isinstance(self.added_services, str):
            added_services = self.added_services
        elif isinstance(self.added_services, str):
            added_services = self.added_services
        else:
            added_services = self.added_services


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "blockInternationalInbound": block_international_inbound,
            "allowNzInbound": allow_nz_inbound,
            "billingSms": billing_sms,
            "isBilled": is_billed,
            "allowApiKeys": allow_api_keys,
            "billingDay": billing_day,
            "pendingBillingDay": pending_billing_day,
            "addedServices": added_services,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.end_user_settings_pending_billing_day_type_0 import EndUserSettingsPendingBillingDayType0 # noqa: PLC0415
        d = dict(src_dict)
        block_international_inbound = d.pop("blockInternationalInbound")

        allow_nz_inbound = d.pop("allowNzInbound")

        billing_sms = d.pop("billingSms")

        is_billed = d.pop("isBilled")

        allow_api_keys = d.pop("allowApiKeys")

        def _parse_billing_day(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        billing_day = _parse_billing_day(d.pop("billingDay"))


        def _parse_pending_billing_day(data: object) -> EndUserSettingsPendingBillingDayType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                pending_billing_day_type_0 = EndUserSettingsPendingBillingDayType0.from_dict(data)



                return pending_billing_day_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserSettingsPendingBillingDayType0 | None, data)

        pending_billing_day = _parse_pending_billing_day(d.pop("pendingBillingDay"))


        def _parse_added_services(data: object) -> EndUserSettingsAddedServicesType1 | EndUserSettingsAddedServicesType2Type1 | EndUserSettingsAddedServicesType3Type1 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                added_services_type_1 = check_end_user_settings_added_services_type_1(data)



                return added_services_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                added_services_type_2_type_1 = check_end_user_settings_added_services_type_2_type_1(data)



                return added_services_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                added_services_type_3_type_1 = check_end_user_settings_added_services_type_3_type_1(data)



                return added_services_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserSettingsAddedServicesType1 | EndUserSettingsAddedServicesType2Type1 | EndUserSettingsAddedServicesType3Type1 | None, data)

        added_services = _parse_added_services(d.pop("addedServices"))


        end_user_settings = cls(
            block_international_inbound=block_international_inbound,
            allow_nz_inbound=allow_nz_inbound,
            billing_sms=billing_sms,
            is_billed=is_billed,
            allow_api_keys=allow_api_keys,
            billing_day=billing_day,
            pending_billing_day=pending_billing_day,
            added_services=added_services,
        )


        end_user_settings.additional_properties = d
        return end_user_settings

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
