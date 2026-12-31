from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.number_routing_step_disconnect_response_type_1 import check_number_routing_step_disconnect_response_type_1
from ..models.number_routing_step_disconnect_response_type_1 import NumberRoutingStepDisconnectResponseType1
from ..models.number_routing_step_disconnect_response_type_2_type_1 import check_number_routing_step_disconnect_response_type_2_type_1
from ..models.number_routing_step_disconnect_response_type_2_type_1 import NumberRoutingStepDisconnectResponseType2Type1
from ..models.number_routing_step_disconnect_response_type_3_type_1 import check_number_routing_step_disconnect_response_type_3_type_1
from ..models.number_routing_step_disconnect_response_type_3_type_1 import NumberRoutingStepDisconnectResponseType3Type1
from ..models.number_routing_step_redirect_caller_id_type_1 import check_number_routing_step_redirect_caller_id_type_1
from ..models.number_routing_step_redirect_caller_id_type_1 import NumberRoutingStepRedirectCallerIdType1
from ..models.number_routing_step_redirect_caller_id_type_2_type_1 import check_number_routing_step_redirect_caller_id_type_2_type_1
from ..models.number_routing_step_redirect_caller_id_type_2_type_1 import NumberRoutingStepRedirectCallerIdType2Type1
from ..models.number_routing_step_redirect_caller_id_type_3_type_1 import check_number_routing_step_redirect_caller_id_type_3_type_1
from ..models.number_routing_step_redirect_caller_id_type_3_type_1 import NumberRoutingStepRedirectCallerIdType3Type1
from ..models.number_routing_step_route_type import check_number_routing_step_route_type
from ..models.number_routing_step_route_type import NumberRoutingStepRouteType
from ..models.number_routing_step_timezone import check_number_routing_step_timezone
from ..models.number_routing_step_timezone import NumberRoutingStepTimezone
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.number_routing_step_failover_type_0 import NumberRoutingStepFailoverType0
  from ..models.number_routing_step_fallback import NumberRoutingStepFallback
  from ..models.number_routing_step_rules_item import NumberRoutingStepRulesItem
  from ..models.number_routing_step_windows_item import NumberRoutingStepWindowsItem
  from ..models.sip_agent_type_0 import SipAgentType0
  from ..models.voicemail_box_type_0 import VoicemailBoxType0





T = TypeVar("T", bound="NumberRoutingStep")



@_attrs_define
class NumberRoutingStep:
    """ One route in a number's routing chain. The first step takes the call. Each step with a `failover` hands the call to
    the next step when it fails. A chain has at most 4 steps. A `time_of_day` step picks a destination by the time. A
    `geographic` step picks one by where the caller is, on 13, 1300 and 1800 numbers only. Each falls back to
    `fallback`. Their destinations are plain routes, not another time-of-day or geographic step. A step you read back
    always carries `routeType`, `routeTarget`, `disconnectResponse`, `redirectCallerId`, `label`, `voicemailBox`,
    `sipAgent` and `failover`. A step you send needs only `routeType`. A field you leave out is read as null, and
    `disconnectResponse` as `hangup`. Nothing can follow a `voicemail` step: one with a `failover`, or with a step after
    it, is a `422`.

        Attributes:
            route_type (NumberRoutingStepRouteType): Where this step sends the call. Only we set `route_to_server`. You can
                read a chain that has one, but you cannot send it back. `fax2email` needs the number on a fax plan. `voicemail`
                records a message to the mailbox in `voicemailBox`. `ai_agent` sends the call to an AI agent at a SIP address,
                over TLS and SRTP unless `sipAgent` says otherwise. `application` offers the call to one of your Voice API
                applications.
            route_target (None | str | Unset): What it holds depends on `routeType`. It is a trunk's `sipUsername` or its
                `id`, a phone number, a SIP URI, or an email address. You can send either the `sipUsername` or the `id` of a
                trunk. It reads back as the `sipUsername`, or the `id` for a trunk with none, such as an IP-authenticated trunk.
                A Teams Direct Routing service is sent and reads back by its `label`, and a Voice API application by its `id`. A
                SIP URI starts `sip:` or `sips:` and is not a private or reserved address. Null for `disconnected`,
                `time_of_day` and `geographic`. A phone number is never 000, 112, 106 or 111, in any form (`+61000`, `0061112`,
                `1831000`, `+64111`). That is a `422`, "Calls can’t be diverted to an emergency number." For `voicemail` it
                reads back as the mailbox's first address; send `voicemailBox` instead.
            disconnect_response (None | NumberRoutingStepDisconnectResponseType1 |
                NumberRoutingStepDisconnectResponseType2Type1 | NumberRoutingStepDisconnectResponseType3Type1 | Unset): For
                `disconnected`, what the caller hears. It is `hangup` when you send none. Null for every other route type.
            redirect_caller_id (None | NumberRoutingStepRedirectCallerIdType1 | NumberRoutingStepRedirectCallerIdType2Type1
                | NumberRoutingStepRedirectCallerIdType3Type1 | Unset): For `redirect`, the caller ID the forwarded call shows.
                It is the original caller's (the default) or this number. Null for every other route type.
            label (None | str | Unset): Your name for this step; null for none.
            voicemail_box (None | Unset | VoicemailBoxType0): The mailbox a `voicemail` route records to, on your account.
                Each message is emailed, with its recording, to every address in `emails`, and sends `voice.voicemail.received`
                with the number as `serviceId`. Null on every other route type. Sent with a route that already records to a
                mailbox, it changes that mailbox: leave `emails` out to keep the addresses, and `pin` out to keep the PIN. A new
                mailbox needs `emails`.
            sip_agent (None | SipAgentType0 | Unset): How an `ai_agent` route reaches your AI agent. `routeTarget` is the
                agent's SIP address. TLS and SRTP are on unless you send them as false, and transfers are off unless you send
                `allowTransfers` as true. The login is only for an agent that asks for one. Null on every other route type.
            failover (None | NumberRoutingStepFailoverType0 | Unset): When the call moves on to the next step. Null on the
                last step, and on a step that never fails over.
            timezone (NumberRoutingStepTimezone | Unset): The time zone its windows are in. Required for `time_of_day`, and
                only there.
            windows (list[NumberRoutingStepWindowsItem] | Unset): Required for `time_of_day`, and only there. We check them
                in order, and the first match takes the call.
            rules (list[NumberRoutingStepRulesItem] | Unset): Required for `geographic`, and only there. We check them in
                order, and the first match takes the call.
            fallback (NumberRoutingStepFallback | Unset): Where the call goes when no window or rule matches. Required for
                `time_of_day` and `geographic`.
     """

    route_type: NumberRoutingStepRouteType
    route_target: None | str | Unset = UNSET
    disconnect_response: None | NumberRoutingStepDisconnectResponseType1 | NumberRoutingStepDisconnectResponseType2Type1 | NumberRoutingStepDisconnectResponseType3Type1 | Unset = UNSET
    redirect_caller_id: None | NumberRoutingStepRedirectCallerIdType1 | NumberRoutingStepRedirectCallerIdType2Type1 | NumberRoutingStepRedirectCallerIdType3Type1 | Unset = UNSET
    label: None | str | Unset = UNSET
    voicemail_box: None | Unset | VoicemailBoxType0 = UNSET
    sip_agent: None | SipAgentType0 | Unset = UNSET
    failover: None | NumberRoutingStepFailoverType0 | Unset = UNSET
    timezone: NumberRoutingStepTimezone | Unset = UNSET
    windows: list[NumberRoutingStepWindowsItem] | Unset = UNSET
    rules: list[NumberRoutingStepRulesItem] | Unset = UNSET
    fallback: NumberRoutingStepFallback | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.number_routing_step_failover_type_0 import NumberRoutingStepFailoverType0 # noqa: PLC0415
        from ..models.number_routing_step_fallback import NumberRoutingStepFallback # noqa: PLC0415
        from ..models.number_routing_step_rules_item import NumberRoutingStepRulesItem # noqa: PLC0415
        from ..models.number_routing_step_windows_item import NumberRoutingStepWindowsItem # noqa: PLC0415
        from ..models.sip_agent_type_0 import SipAgentType0 # noqa: PLC0415
        from ..models.voicemail_box_type_0 import VoicemailBoxType0 # noqa: PLC0415
        route_type: str = self.route_type

        route_target: None | str | Unset
        if isinstance(self.route_target, Unset):
            route_target = UNSET
        else:
            route_target = self.route_target

        disconnect_response: None | str | Unset
        if isinstance(self.disconnect_response, Unset):
            disconnect_response = UNSET
        elif isinstance(self.disconnect_response, str):
            disconnect_response = self.disconnect_response
        elif isinstance(self.disconnect_response, str):
            disconnect_response = self.disconnect_response
        elif isinstance(self.disconnect_response, str):
            disconnect_response = self.disconnect_response
        else:
            disconnect_response = self.disconnect_response

        redirect_caller_id: None | str | Unset
        if isinstance(self.redirect_caller_id, Unset):
            redirect_caller_id = UNSET
        elif isinstance(self.redirect_caller_id, str):
            redirect_caller_id = self.redirect_caller_id
        elif isinstance(self.redirect_caller_id, str):
            redirect_caller_id = self.redirect_caller_id
        elif isinstance(self.redirect_caller_id, str):
            redirect_caller_id = self.redirect_caller_id
        else:
            redirect_caller_id = self.redirect_caller_id

        label: None | str | Unset
        if isinstance(self.label, Unset):
            label = UNSET
        else:
            label = self.label

        voicemail_box: dict[str, Any] | None | Unset
        if isinstance(self.voicemail_box, Unset):
            voicemail_box = UNSET
        elif isinstance(self.voicemail_box, VoicemailBoxType0):
            voicemail_box = self.voicemail_box.to_dict()
        else:
            voicemail_box = self.voicemail_box

        sip_agent: dict[str, Any] | None | Unset
        if isinstance(self.sip_agent, Unset):
            sip_agent = UNSET
        elif isinstance(self.sip_agent, SipAgentType0):
            sip_agent = self.sip_agent.to_dict()
        else:
            sip_agent = self.sip_agent

        failover: dict[str, Any] | None | Unset
        if isinstance(self.failover, Unset):
            failover = UNSET
        elif isinstance(self.failover, NumberRoutingStepFailoverType0):
            failover = self.failover.to_dict()
        else:
            failover = self.failover

        timezone: str | Unset = UNSET
        if not isinstance(self.timezone, Unset):
            timezone = self.timezone


        windows: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.windows, Unset):
            windows = []
            for windows_item_data in self.windows:
                windows_item = windows_item_data.to_dict()
                windows.append(windows_item)



        rules: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rules, Unset):
            rules = []
            for rules_item_data in self.rules:
                rules_item = rules_item_data.to_dict()
                rules.append(rules_item)



        fallback: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fallback, Unset):
            fallback = self.fallback.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "routeType": route_type,
        })
        if route_target is not UNSET:
            field_dict["routeTarget"] = route_target
        if disconnect_response is not UNSET:
            field_dict["disconnectResponse"] = disconnect_response
        if redirect_caller_id is not UNSET:
            field_dict["redirectCallerId"] = redirect_caller_id
        if label is not UNSET:
            field_dict["label"] = label
        if voicemail_box is not UNSET:
            field_dict["voicemailBox"] = voicemail_box
        if sip_agent is not UNSET:
            field_dict["sipAgent"] = sip_agent
        if failover is not UNSET:
            field_dict["failover"] = failover
        if timezone is not UNSET:
            field_dict["timezone"] = timezone
        if windows is not UNSET:
            field_dict["windows"] = windows
        if rules is not UNSET:
            field_dict["rules"] = rules
        if fallback is not UNSET:
            field_dict["fallback"] = fallback

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.number_routing_step_failover_type_0 import NumberRoutingStepFailoverType0 # noqa: PLC0415
        from ..models.number_routing_step_fallback import NumberRoutingStepFallback # noqa: PLC0415
        from ..models.number_routing_step_rules_item import NumberRoutingStepRulesItem # noqa: PLC0415
        from ..models.number_routing_step_windows_item import NumberRoutingStepWindowsItem # noqa: PLC0415
        from ..models.sip_agent_type_0 import SipAgentType0 # noqa: PLC0415
        from ..models.voicemail_box_type_0 import VoicemailBoxType0 # noqa: PLC0415
        d = dict(src_dict)
        route_type = check_number_routing_step_route_type(d.pop("routeType"))




        def _parse_route_target(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        route_target = _parse_route_target(d.pop("routeTarget", UNSET))


        def _parse_disconnect_response(data: object) -> None | NumberRoutingStepDisconnectResponseType1 | NumberRoutingStepDisconnectResponseType2Type1 | NumberRoutingStepDisconnectResponseType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                disconnect_response_type_1 = check_number_routing_step_disconnect_response_type_1(data)



                return disconnect_response_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                disconnect_response_type_2_type_1 = check_number_routing_step_disconnect_response_type_2_type_1(data)



                return disconnect_response_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                disconnect_response_type_3_type_1 = check_number_routing_step_disconnect_response_type_3_type_1(data)



                return disconnect_response_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | NumberRoutingStepDisconnectResponseType1 | NumberRoutingStepDisconnectResponseType2Type1 | NumberRoutingStepDisconnectResponseType3Type1 | Unset, data)

        disconnect_response = _parse_disconnect_response(d.pop("disconnectResponse", UNSET))


        def _parse_redirect_caller_id(data: object) -> None | NumberRoutingStepRedirectCallerIdType1 | NumberRoutingStepRedirectCallerIdType2Type1 | NumberRoutingStepRedirectCallerIdType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                redirect_caller_id_type_1 = check_number_routing_step_redirect_caller_id_type_1(data)



                return redirect_caller_id_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                redirect_caller_id_type_2_type_1 = check_number_routing_step_redirect_caller_id_type_2_type_1(data)



                return redirect_caller_id_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                redirect_caller_id_type_3_type_1 = check_number_routing_step_redirect_caller_id_type_3_type_1(data)



                return redirect_caller_id_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | NumberRoutingStepRedirectCallerIdType1 | NumberRoutingStepRedirectCallerIdType2Type1 | NumberRoutingStepRedirectCallerIdType3Type1 | Unset, data)

        redirect_caller_id = _parse_redirect_caller_id(d.pop("redirectCallerId", UNSET))


        def _parse_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label = _parse_label(d.pop("label", UNSET))


        def _parse_voicemail_box(data: object) -> None | Unset | VoicemailBoxType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_voicemail_box_type_0 = VoicemailBoxType0.from_dict(data)



                return componentsschemas_voicemail_box_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | VoicemailBoxType0, data)

        voicemail_box = _parse_voicemail_box(d.pop("voicemailBox", UNSET))


        def _parse_sip_agent(data: object) -> None | SipAgentType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_sip_agent_type_0 = SipAgentType0.from_dict(data)



                return componentsschemas_sip_agent_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SipAgentType0 | Unset, data)

        sip_agent = _parse_sip_agent(d.pop("sipAgent", UNSET))


        def _parse_failover(data: object) -> None | NumberRoutingStepFailoverType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                failover_type_0 = NumberRoutingStepFailoverType0.from_dict(data)



                return failover_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | NumberRoutingStepFailoverType0 | Unset, data)

        failover = _parse_failover(d.pop("failover", UNSET))


        _timezone = d.pop("timezone", UNSET)
        timezone: NumberRoutingStepTimezone | Unset
        if isinstance(_timezone,  Unset):
            timezone = UNSET
        else:
            timezone = check_number_routing_step_timezone(_timezone)




        _windows = d.pop("windows", UNSET)
        windows: list[NumberRoutingStepWindowsItem] | Unset = UNSET
        if _windows is not UNSET:
            windows = []
            for windows_item_data in _windows:
                windows_item = NumberRoutingStepWindowsItem.from_dict(windows_item_data)



                windows.append(windows_item)


        _rules = d.pop("rules", UNSET)
        rules: list[NumberRoutingStepRulesItem] | Unset = UNSET
        if _rules is not UNSET:
            rules = []
            for rules_item_data in _rules:
                rules_item = NumberRoutingStepRulesItem.from_dict(rules_item_data)



                rules.append(rules_item)


        _fallback = d.pop("fallback", UNSET)
        fallback: NumberRoutingStepFallback | Unset
        if isinstance(_fallback,  Unset):
            fallback = UNSET
        else:
            fallback = NumberRoutingStepFallback.from_dict(_fallback)




        number_routing_step = cls(
            route_type=route_type,
            route_target=route_target,
            disconnect_response=disconnect_response,
            redirect_caller_id=redirect_caller_id,
            label=label,
            voicemail_box=voicemail_box,
            sip_agent=sip_agent,
            failover=failover,
            timezone=timezone,
            windows=windows,
            rules=rules,
            fallback=fallback,
        )


        number_routing_step.additional_properties = d
        return number_routing_step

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
