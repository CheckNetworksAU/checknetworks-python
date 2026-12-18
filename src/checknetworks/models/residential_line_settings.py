from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.calling_permission import CallingPermission
from ..models.calling_permission import check_calling_permission
from ..models.residential_line_settings_currency import check_residential_line_settings_currency
from ..models.residential_line_settings_currency import ResidentialLineSettingsCurrency
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.conditional_forward import ConditionalForward
  from ..models.no_answer_forward import NoAnswerForward
  from ..models.residential_line_settings_forwarding import ResidentialLineSettingsForwarding
  from ..models.residential_line_settings_international_hold_type_0 import ResidentialLineSettingsInternationalHoldType0





T = TypeVar("T", bound="ResidentialLineSettings")



@_attrs_define
class ResidentialLineSettings:
    """ A residential line's call settings. Its end user can change the same settings from the phone with star codes. They
    are *72 and *73 for forwarding, and *78 and *79 for Do Not Disturb.

        Attributes:
            forwarding (ResidentialLineSettingsForwarding | Unset): Forward every call to another number.
            do_not_disturb (bool | Unset): Send every incoming call straight to voicemail.
            anonymous_reject (bool | Unset): Refuse incoming calls that withhold their number.
            call_waiting (bool | Unset): Let a second call through while the line is on a call.
            forward_busy (ConditionalForward | Unset): A forward that applies only when the line can't take the call.
                Forwarding every call (`forwarding`) comes first. A forward that doesn't connect leaves the caller with the
                line's voicemail.
            forward_no_answer (NoAnswerForward | Unset): A forward for a call the line does not answer: a ConditionalForward
                with how long the line rings first. Forwarding every call (`forwarding`) comes first. A forward that doesn't
                connect leaves the caller with the line's voicemail. Written out flat rather than as an allOf, which the .NET
                client's generator reads as a circular reference.
            forward_unreachable (ConditionalForward | Unset): A forward that applies only when the line can't take the call.
                Forwarding every call (`forwarding`) comes first. A forward that doesn't connect leaves the caller with the
                line's voicemail.
            blocked_callers (list[str] | Unset): Callers this line refuses before it rings: never forwarded or sent to
                voicemail. Send them as dialled in Australia or in international format; they are returned in E.164. Sending the
                list replaces it. Example: ['+61412345678'].
            calling_permissions (list[CallingPermission] | Unset): The calling-permission classes applied to this line,
                which is its call barring. `AUEmergency` and `AUFreecall` are always listed. We never bar 000 or freecall
                numbers.
            max_international (int | None | Unset): Maximum concurrent international calls. **Null means no line-level
                limit.** It is not capped at zero. Setting it to `0` is different, and blocks international calling on this
                line. A limit applies only while `International` is among `callingPermissions`. Without it this is null.
            international_hold (None | ResidentialLineSettingsInternationalHoldType0 | Unset): An international-cap hold on
                the line, or null. While it is in force we refuse the line's international calls. Calls within Australia, and
                000, still go. Raise a support ticket to have it released.
            allowed_countries (list[str] | None | Unset): This line's own list of countries it may call (ISO 3166 alpha-2),
                or null when it follows your account's list. Example: ['GB'].
            effective_allowed_countries (list[str] | Unset): The countries this line's international calls may reach. It is
                the line's own list, else your account's. We refuse a call to any other country. Calls to Australia and New
                Zealand follow `callingPermissions`. New Zealand is `NZMobile` and `NZNational`, and is never in a list. High-
                risk destinations stay blocked whatever the list says. 000 always connects. Example: ['GB', 'US'].
            follows_account_list (bool | Unset): True when the line has no list of its own and follows your account's.
            daily_spend_cap_ex_gst (None | str | Unset): The line's daily spend cap, ex GST, as a dollar string. Null is no
                cap. We measure the cap on our rated cost to you for the line's outbound calls since midnight Brisbane time.
                Example: 50.00.
            daily_spend_cap_gst (None | str | Unset): The GST on the cap. Example: 5.00.
            daily_spend_cap_inc_gst (None | str | Unset): The cap with GST. Example: 55.00.
            spend_today_ex_gst (str | Unset): The line's outbound calls today, ex GST, since midnight Brisbane time. A call
                counts when it ends, so calls still up are not in it yet. Example: 12.40.
            spend_today_gst (str | Unset):  Example: 1.24.
            spend_today_inc_gst (str | Unset):  Example: 13.64.
            spend_cap_held (bool | Unset): True while the line is held for reaching its daily spend cap. We refuse its
                outbound calls, all but 000 and 1800. Inbound calls are not affected.
            spend_cap_releases_at (datetime.datetime | None | Unset): When the hold lifts by itself, the next midnight
                Brisbane time. Null when the line is not held. Release a Residential Line's Spend Cap Hold lifts it sooner.
            currency (ResidentialLineSettingsCurrency | Unset):
     """

    forwarding: ResidentialLineSettingsForwarding | Unset = UNSET
    do_not_disturb: bool | Unset = UNSET
    anonymous_reject: bool | Unset = UNSET
    call_waiting: bool | Unset = UNSET
    forward_busy: ConditionalForward | Unset = UNSET
    forward_no_answer: NoAnswerForward | Unset = UNSET
    forward_unreachable: ConditionalForward | Unset = UNSET
    blocked_callers: list[str] | Unset = UNSET
    calling_permissions: list[CallingPermission] | Unset = UNSET
    max_international: int | None | Unset = UNSET
    international_hold: None | ResidentialLineSettingsInternationalHoldType0 | Unset = UNSET
    allowed_countries: list[str] | None | Unset = UNSET
    effective_allowed_countries: list[str] | Unset = UNSET
    follows_account_list: bool | Unset = UNSET
    daily_spend_cap_ex_gst: None | str | Unset = UNSET
    daily_spend_cap_gst: None | str | Unset = UNSET
    daily_spend_cap_inc_gst: None | str | Unset = UNSET
    spend_today_ex_gst: str | Unset = UNSET
    spend_today_gst: str | Unset = UNSET
    spend_today_inc_gst: str | Unset = UNSET
    spend_cap_held: bool | Unset = UNSET
    spend_cap_releases_at: datetime.datetime | None | Unset = UNSET
    currency: ResidentialLineSettingsCurrency | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.conditional_forward import ConditionalForward # noqa: PLC0415
        from ..models.no_answer_forward import NoAnswerForward # noqa: PLC0415
        from ..models.residential_line_settings_forwarding import ResidentialLineSettingsForwarding # noqa: PLC0415
        from ..models.residential_line_settings_international_hold_type_0 import ResidentialLineSettingsInternationalHoldType0 # noqa: PLC0415
        forwarding: dict[str, Any] | Unset = UNSET
        if not isinstance(self.forwarding, Unset):
            forwarding = self.forwarding.to_dict()

        do_not_disturb = self.do_not_disturb

        anonymous_reject = self.anonymous_reject

        call_waiting = self.call_waiting

        forward_busy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.forward_busy, Unset):
            forward_busy = self.forward_busy.to_dict()

        forward_no_answer: dict[str, Any] | Unset = UNSET
        if not isinstance(self.forward_no_answer, Unset):
            forward_no_answer = self.forward_no_answer.to_dict()

        forward_unreachable: dict[str, Any] | Unset = UNSET
        if not isinstance(self.forward_unreachable, Unset):
            forward_unreachable = self.forward_unreachable.to_dict()

        blocked_callers: list[str] | Unset = UNSET
        if not isinstance(self.blocked_callers, Unset):
            blocked_callers = self.blocked_callers



        calling_permissions: list[str] | Unset = UNSET
        if not isinstance(self.calling_permissions, Unset):
            calling_permissions = []
            for calling_permissions_item_data in self.calling_permissions:
                calling_permissions_item: str = calling_permissions_item_data
                calling_permissions.append(calling_permissions_item)



        max_international: int | None | Unset
        if isinstance(self.max_international, Unset):
            max_international = UNSET
        else:
            max_international = self.max_international

        international_hold: dict[str, Any] | None | Unset
        if isinstance(self.international_hold, Unset):
            international_hold = UNSET
        elif isinstance(self.international_hold, ResidentialLineSettingsInternationalHoldType0):
            international_hold = self.international_hold.to_dict()
        else:
            international_hold = self.international_hold

        allowed_countries: list[str] | None | Unset
        if isinstance(self.allowed_countries, Unset):
            allowed_countries = UNSET
        elif isinstance(self.allowed_countries, list):
            allowed_countries = self.allowed_countries


        else:
            allowed_countries = self.allowed_countries

        effective_allowed_countries: list[str] | Unset = UNSET
        if not isinstance(self.effective_allowed_countries, Unset):
            effective_allowed_countries = self.effective_allowed_countries



        follows_account_list = self.follows_account_list

        daily_spend_cap_ex_gst: None | str | Unset
        if isinstance(self.daily_spend_cap_ex_gst, Unset):
            daily_spend_cap_ex_gst = UNSET
        else:
            daily_spend_cap_ex_gst = self.daily_spend_cap_ex_gst

        daily_spend_cap_gst: None | str | Unset
        if isinstance(self.daily_spend_cap_gst, Unset):
            daily_spend_cap_gst = UNSET
        else:
            daily_spend_cap_gst = self.daily_spend_cap_gst

        daily_spend_cap_inc_gst: None | str | Unset
        if isinstance(self.daily_spend_cap_inc_gst, Unset):
            daily_spend_cap_inc_gst = UNSET
        else:
            daily_spend_cap_inc_gst = self.daily_spend_cap_inc_gst

        spend_today_ex_gst = self.spend_today_ex_gst

        spend_today_gst = self.spend_today_gst

        spend_today_inc_gst = self.spend_today_inc_gst

        spend_cap_held = self.spend_cap_held

        spend_cap_releases_at: None | str | Unset
        if isinstance(self.spend_cap_releases_at, Unset):
            spend_cap_releases_at = UNSET
        elif isinstance(self.spend_cap_releases_at, datetime.datetime):
            spend_cap_releases_at = self.spend_cap_releases_at.isoformat()
        else:
            spend_cap_releases_at = self.spend_cap_releases_at

        currency: str | Unset = UNSET
        if not isinstance(self.currency, Unset):
            currency = self.currency



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if forwarding is not UNSET:
            field_dict["forwarding"] = forwarding
        if do_not_disturb is not UNSET:
            field_dict["doNotDisturb"] = do_not_disturb
        if anonymous_reject is not UNSET:
            field_dict["anonymousReject"] = anonymous_reject
        if call_waiting is not UNSET:
            field_dict["callWaiting"] = call_waiting
        if forward_busy is not UNSET:
            field_dict["forwardBusy"] = forward_busy
        if forward_no_answer is not UNSET:
            field_dict["forwardNoAnswer"] = forward_no_answer
        if forward_unreachable is not UNSET:
            field_dict["forwardUnreachable"] = forward_unreachable
        if blocked_callers is not UNSET:
            field_dict["blockedCallers"] = blocked_callers
        if calling_permissions is not UNSET:
            field_dict["callingPermissions"] = calling_permissions
        if max_international is not UNSET:
            field_dict["maxInternational"] = max_international
        if international_hold is not UNSET:
            field_dict["internationalHold"] = international_hold
        if allowed_countries is not UNSET:
            field_dict["allowedCountries"] = allowed_countries
        if effective_allowed_countries is not UNSET:
            field_dict["effectiveAllowedCountries"] = effective_allowed_countries
        if follows_account_list is not UNSET:
            field_dict["followsAccountList"] = follows_account_list
        if daily_spend_cap_ex_gst is not UNSET:
            field_dict["dailySpendCapExGst"] = daily_spend_cap_ex_gst
        if daily_spend_cap_gst is not UNSET:
            field_dict["dailySpendCapGst"] = daily_spend_cap_gst
        if daily_spend_cap_inc_gst is not UNSET:
            field_dict["dailySpendCapIncGst"] = daily_spend_cap_inc_gst
        if spend_today_ex_gst is not UNSET:
            field_dict["spendTodayExGst"] = spend_today_ex_gst
        if spend_today_gst is not UNSET:
            field_dict["spendTodayGst"] = spend_today_gst
        if spend_today_inc_gst is not UNSET:
            field_dict["spendTodayIncGst"] = spend_today_inc_gst
        if spend_cap_held is not UNSET:
            field_dict["spendCapHeld"] = spend_cap_held
        if spend_cap_releases_at is not UNSET:
            field_dict["spendCapReleasesAt"] = spend_cap_releases_at
        if currency is not UNSET:
            field_dict["currency"] = currency

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.conditional_forward import ConditionalForward # noqa: PLC0415
        from ..models.no_answer_forward import NoAnswerForward # noqa: PLC0415
        from ..models.residential_line_settings_forwarding import ResidentialLineSettingsForwarding # noqa: PLC0415
        from ..models.residential_line_settings_international_hold_type_0 import ResidentialLineSettingsInternationalHoldType0 # noqa: PLC0415
        d = dict(src_dict)
        _forwarding = d.pop("forwarding", UNSET)
        forwarding: ResidentialLineSettingsForwarding | Unset
        if isinstance(_forwarding,  Unset):
            forwarding = UNSET
        else:
            forwarding = ResidentialLineSettingsForwarding.from_dict(_forwarding)




        do_not_disturb = d.pop("doNotDisturb", UNSET)

        anonymous_reject = d.pop("anonymousReject", UNSET)

        call_waiting = d.pop("callWaiting", UNSET)

        _forward_busy = d.pop("forwardBusy", UNSET)
        forward_busy: ConditionalForward | Unset
        if isinstance(_forward_busy,  Unset):
            forward_busy = UNSET
        else:
            forward_busy = ConditionalForward.from_dict(_forward_busy)




        _forward_no_answer = d.pop("forwardNoAnswer", UNSET)
        forward_no_answer: NoAnswerForward | Unset
        if isinstance(_forward_no_answer,  Unset):
            forward_no_answer = UNSET
        else:
            forward_no_answer = NoAnswerForward.from_dict(_forward_no_answer)




        _forward_unreachable = d.pop("forwardUnreachable", UNSET)
        forward_unreachable: ConditionalForward | Unset
        if isinstance(_forward_unreachable,  Unset):
            forward_unreachable = UNSET
        else:
            forward_unreachable = ConditionalForward.from_dict(_forward_unreachable)




        blocked_callers = cast(list[str], d.pop("blockedCallers", UNSET))


        _calling_permissions = d.pop("callingPermissions", UNSET)
        calling_permissions: list[CallingPermission] | Unset = UNSET
        if _calling_permissions is not UNSET:
            calling_permissions = []
            for calling_permissions_item_data in _calling_permissions:
                calling_permissions_item = check_calling_permission(calling_permissions_item_data)



                calling_permissions.append(calling_permissions_item)


        def _parse_max_international(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_international = _parse_max_international(d.pop("maxInternational", UNSET))


        def _parse_international_hold(data: object) -> None | ResidentialLineSettingsInternationalHoldType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                international_hold_type_0 = ResidentialLineSettingsInternationalHoldType0.from_dict(data)



                return international_hold_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ResidentialLineSettingsInternationalHoldType0 | Unset, data)

        international_hold = _parse_international_hold(d.pop("internationalHold", UNSET))


        def _parse_allowed_countries(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                allowed_countries_type_0 = cast(list[str], data)

                return allowed_countries_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        allowed_countries = _parse_allowed_countries(d.pop("allowedCountries", UNSET))


        effective_allowed_countries = cast(list[str], d.pop("effectiveAllowedCountries", UNSET))


        follows_account_list = d.pop("followsAccountList", UNSET)

        def _parse_daily_spend_cap_ex_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        daily_spend_cap_ex_gst = _parse_daily_spend_cap_ex_gst(d.pop("dailySpendCapExGst", UNSET))


        def _parse_daily_spend_cap_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        daily_spend_cap_gst = _parse_daily_spend_cap_gst(d.pop("dailySpendCapGst", UNSET))


        def _parse_daily_spend_cap_inc_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        daily_spend_cap_inc_gst = _parse_daily_spend_cap_inc_gst(d.pop("dailySpendCapIncGst", UNSET))


        spend_today_ex_gst = d.pop("spendTodayExGst", UNSET)

        spend_today_gst = d.pop("spendTodayGst", UNSET)

        spend_today_inc_gst = d.pop("spendTodayIncGst", UNSET)

        spend_cap_held = d.pop("spendCapHeld", UNSET)

        def _parse_spend_cap_releases_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                spend_cap_releases_at_type_0 = datetime.datetime.fromisoformat(data)



                return spend_cap_releases_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        spend_cap_releases_at = _parse_spend_cap_releases_at(d.pop("spendCapReleasesAt", UNSET))


        _currency = d.pop("currency", UNSET)
        currency: ResidentialLineSettingsCurrency | Unset
        if isinstance(_currency,  Unset):
            currency = UNSET
        else:
            currency = check_residential_line_settings_currency(_currency)




        residential_line_settings = cls(
            forwarding=forwarding,
            do_not_disturb=do_not_disturb,
            anonymous_reject=anonymous_reject,
            call_waiting=call_waiting,
            forward_busy=forward_busy,
            forward_no_answer=forward_no_answer,
            forward_unreachable=forward_unreachable,
            blocked_callers=blocked_callers,
            calling_permissions=calling_permissions,
            max_international=max_international,
            international_hold=international_hold,
            allowed_countries=allowed_countries,
            effective_allowed_countries=effective_allowed_countries,
            follows_account_list=follows_account_list,
            daily_spend_cap_ex_gst=daily_spend_cap_ex_gst,
            daily_spend_cap_gst=daily_spend_cap_gst,
            daily_spend_cap_inc_gst=daily_spend_cap_inc_gst,
            spend_today_ex_gst=spend_today_ex_gst,
            spend_today_gst=spend_today_gst,
            spend_today_inc_gst=spend_today_inc_gst,
            spend_cap_held=spend_cap_held,
            spend_cap_releases_at=spend_cap_releases_at,
            currency=currency,
        )


        residential_line_settings.additional_properties = d
        return residential_line_settings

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
