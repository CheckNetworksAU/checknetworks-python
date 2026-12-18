from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.calling_permission import CallingPermission
from ..models.calling_permission import check_calling_permission
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.conditional_forward import ConditionalForward
  from ..models.no_answer_forward import NoAnswerForward
  from ..models.update_residential_line_settings_body_forwarding import UpdateResidentialLineSettingsBodyForwarding





T = TypeVar("T", bound="UpdateResidentialLineSettingsBody")



@_attrs_define
class UpdateResidentialLineSettingsBody:
    """ 
        Attributes:
            forwarding (UpdateResidentialLineSettingsBodyForwarding | Unset):
            do_not_disturb (bool | Unset):
            anonymous_reject (bool | Unset):
            call_waiting (bool | Unset):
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
            blocked_callers (list[str] | Unset): The numbers the line refuses. It replaces the current list; an empty list
                blocks no one. An entry that is not a phone number of 6 to 15 digits is a `422`. Example: ['0412 345 678'].
            calling_permissions (list[CallingPermission] | Unset): The line's call barring. It is the calling-permission
                classes the line may dial, and it replaces the current list. Add `International` to let the line call overseas,
                or remove it to cut international calling in one call. 000 and freecall are never barred. `AUEmergency` and
                `AUFreecall` stay on whether you send them or not. The answer's `callingPermissionsKept` names any this list
                left out.
            max_international (int | None | Unset): Maximum concurrent international calls. Send null to remove the line's
                own limit. It applies only to a line that may call internationally. A limit sent while `International` is not
                among the calling permissions, after this request's change, is refused with a 422. Removing `International`
                clears the limit.
            allowed_countries (list[str] | None | Unset): This line's own list of countries it may call, as ISO 3166 alpha-2
                codes. The United Kingdom is `GB`. `null` drops the override, so the line follows your account's list again,
                which Get Allowed Countries returns. The list applies when `International` is in `callingPermissions`. Calls to
                Australia and New Zealand follow their own permissions. High-risk destinations stay blocked, and 000 always
                connects.
            daily_spend_cap_ex_gst (None | str | Unset): The most this line's outbound calls may cost in a day, ex GST, as a
                dollar string. At the cap, its new outbound calls stop until midnight Brisbane time. Calls already up carry on.
                Spend counts a call when it ends. A cap at or below `spendTodayExGst` holds the line at once, and `"0.00"` does
                too. The answer then reads `spendCapHeld: true`. Raising the cap above `spendTodayExGst` resumes calls at once.
                `null` removes the cap. 000 always connects. Example: 50.00.
     """

    forwarding: UpdateResidentialLineSettingsBodyForwarding | Unset = UNSET
    do_not_disturb: bool | Unset = UNSET
    anonymous_reject: bool | Unset = UNSET
    call_waiting: bool | Unset = UNSET
    forward_busy: ConditionalForward | Unset = UNSET
    forward_no_answer: NoAnswerForward | Unset = UNSET
    forward_unreachable: ConditionalForward | Unset = UNSET
    blocked_callers: list[str] | Unset = UNSET
    calling_permissions: list[CallingPermission] | Unset = UNSET
    max_international: int | None | Unset = UNSET
    allowed_countries: list[str] | None | Unset = UNSET
    daily_spend_cap_ex_gst: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.conditional_forward import ConditionalForward # noqa: PLC0415
        from ..models.no_answer_forward import NoAnswerForward # noqa: PLC0415
        from ..models.update_residential_line_settings_body_forwarding import UpdateResidentialLineSettingsBodyForwarding # noqa: PLC0415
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

        allowed_countries: list[str] | None | Unset
        if isinstance(self.allowed_countries, Unset):
            allowed_countries = UNSET
        elif isinstance(self.allowed_countries, list):
            allowed_countries = self.allowed_countries


        else:
            allowed_countries = self.allowed_countries

        daily_spend_cap_ex_gst: None | str | Unset
        if isinstance(self.daily_spend_cap_ex_gst, Unset):
            daily_spend_cap_ex_gst = UNSET
        else:
            daily_spend_cap_ex_gst = self.daily_spend_cap_ex_gst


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
        if allowed_countries is not UNSET:
            field_dict["allowedCountries"] = allowed_countries
        if daily_spend_cap_ex_gst is not UNSET:
            field_dict["dailySpendCapExGst"] = daily_spend_cap_ex_gst

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.conditional_forward import ConditionalForward # noqa: PLC0415
        from ..models.no_answer_forward import NoAnswerForward # noqa: PLC0415
        from ..models.update_residential_line_settings_body_forwarding import UpdateResidentialLineSettingsBodyForwarding # noqa: PLC0415
        d = dict(src_dict)
        _forwarding = d.pop("forwarding", UNSET)
        forwarding: UpdateResidentialLineSettingsBodyForwarding | Unset
        if isinstance(_forwarding,  Unset):
            forwarding = UNSET
        else:
            forwarding = UpdateResidentialLineSettingsBodyForwarding.from_dict(_forwarding)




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


        def _parse_daily_spend_cap_ex_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        daily_spend_cap_ex_gst = _parse_daily_spend_cap_ex_gst(d.pop("dailySpendCapExGst", UNSET))


        update_residential_line_settings_body = cls(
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
            allowed_countries=allowed_countries,
            daily_spend_cap_ex_gst=daily_spend_cap_ex_gst,
        )


        update_residential_line_settings_body.additional_properties = d
        return update_residential_line_settings_body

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
