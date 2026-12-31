from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.number_routing_step_rules_item_disconnect_response_type_1 import check_number_routing_step_rules_item_disconnect_response_type_1
from ..models.number_routing_step_rules_item_disconnect_response_type_1 import NumberRoutingStepRulesItemDisconnectResponseType1
from ..models.number_routing_step_rules_item_disconnect_response_type_2_type_1 import check_number_routing_step_rules_item_disconnect_response_type_2_type_1
from ..models.number_routing_step_rules_item_disconnect_response_type_2_type_1 import NumberRoutingStepRulesItemDisconnectResponseType2Type1
from ..models.number_routing_step_rules_item_disconnect_response_type_3_type_1 import check_number_routing_step_rules_item_disconnect_response_type_3_type_1
from ..models.number_routing_step_rules_item_disconnect_response_type_3_type_1 import NumberRoutingStepRulesItemDisconnectResponseType3Type1
from ..models.number_routing_step_rules_item_mode import check_number_routing_step_rules_item_mode
from ..models.number_routing_step_rules_item_mode import NumberRoutingStepRulesItemMode
from ..models.number_routing_step_rules_item_redirect_caller_id_type_1 import check_number_routing_step_rules_item_redirect_caller_id_type_1
from ..models.number_routing_step_rules_item_redirect_caller_id_type_1 import NumberRoutingStepRulesItemRedirectCallerIdType1
from ..models.number_routing_step_rules_item_redirect_caller_id_type_2_type_1 import check_number_routing_step_rules_item_redirect_caller_id_type_2_type_1
from ..models.number_routing_step_rules_item_redirect_caller_id_type_2_type_1 import NumberRoutingStepRulesItemRedirectCallerIdType2Type1
from ..models.number_routing_step_rules_item_redirect_caller_id_type_3_type_1 import check_number_routing_step_rules_item_redirect_caller_id_type_3_type_1
from ..models.number_routing_step_rules_item_redirect_caller_id_type_3_type_1 import NumberRoutingStepRulesItemRedirectCallerIdType3Type1
from ..models.number_routing_step_rules_item_route_type import check_number_routing_step_rules_item_route_type
from ..models.number_routing_step_rules_item_route_type import NumberRoutingStepRulesItemRouteType
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.sip_agent_type_0 import SipAgentType0
  from ..models.voicemail_box_type_0 import VoicemailBoxType0





T = TypeVar("T", bound="NumberRoutingStepRulesItem")



@_attrs_define
class NumberRoutingStepRulesItem:
    """ 
        Attributes:
            mode (NumberRoutingStepRulesItemMode): `state`: callers in `states`. `area`: callers from mobile originating
                location (MOLI) codes in `molis`, or fixed numbers in the standard zone units in `szus`.
            route_type (NumberRoutingStepRulesItemRouteType):
            states (list[str] | Unset):  Example: ['QLD', 'NSW'].
            molis (list[str] | Unset):  Example: ['001'].
            szus (list[str] | Unset):  Example: ['Bowral'].
            route_target (None | str | Unset):
            disconnect_response (None | NumberRoutingStepRulesItemDisconnectResponseType1 |
                NumberRoutingStepRulesItemDisconnectResponseType2Type1 | NumberRoutingStepRulesItemDisconnectResponseType3Type1
                | Unset):
            redirect_caller_id (None | NumberRoutingStepRulesItemRedirectCallerIdType1 |
                NumberRoutingStepRulesItemRedirectCallerIdType2Type1 | NumberRoutingStepRulesItemRedirectCallerIdType3Type1 |
                Unset):
            label (None | str | Unset):
            voicemail_box (None | Unset | VoicemailBoxType0): The mailbox a `voicemail` route records to, on your account.
                Each message is emailed, with its recording, to every address in `emails`, and sends `voice.voicemail.received`
                with the number as `serviceId`. Null on every other route type. Sent with a route that already records to a
                mailbox, it changes that mailbox: leave `emails` out to keep the addresses, and `pin` out to keep the PIN. A new
                mailbox needs `emails`.
            sip_agent (None | SipAgentType0 | Unset): How an `ai_agent` route reaches your AI agent. `routeTarget` is the
                agent's SIP address. TLS and SRTP are on unless you send them as false, and transfers are off unless you send
                `allowTransfers` as true. The login is only for an agent that asks for one. Null on every other route type.
     """

    mode: NumberRoutingStepRulesItemMode
    route_type: NumberRoutingStepRulesItemRouteType
    states: list[str] | Unset = UNSET
    molis: list[str] | Unset = UNSET
    szus: list[str] | Unset = UNSET
    route_target: None | str | Unset = UNSET
    disconnect_response: None | NumberRoutingStepRulesItemDisconnectResponseType1 | NumberRoutingStepRulesItemDisconnectResponseType2Type1 | NumberRoutingStepRulesItemDisconnectResponseType3Type1 | Unset = UNSET
    redirect_caller_id: None | NumberRoutingStepRulesItemRedirectCallerIdType1 | NumberRoutingStepRulesItemRedirectCallerIdType2Type1 | NumberRoutingStepRulesItemRedirectCallerIdType3Type1 | Unset = UNSET
    label: None | str | Unset = UNSET
    voicemail_box: None | Unset | VoicemailBoxType0 = UNSET
    sip_agent: None | SipAgentType0 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.sip_agent_type_0 import SipAgentType0 # noqa: PLC0415
        from ..models.voicemail_box_type_0 import VoicemailBoxType0 # noqa: PLC0415
        mode: str = self.mode

        route_type: str = self.route_type

        states: list[str] | Unset = UNSET
        if not isinstance(self.states, Unset):
            states = self.states



        molis: list[str] | Unset = UNSET
        if not isinstance(self.molis, Unset):
            molis = self.molis



        szus: list[str] | Unset = UNSET
        if not isinstance(self.szus, Unset):
            szus = self.szus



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


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "mode": mode,
            "routeType": route_type,
        })
        if states is not UNSET:
            field_dict["states"] = states
        if molis is not UNSET:
            field_dict["molis"] = molis
        if szus is not UNSET:
            field_dict["szus"] = szus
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

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sip_agent_type_0 import SipAgentType0 # noqa: PLC0415
        from ..models.voicemail_box_type_0 import VoicemailBoxType0 # noqa: PLC0415
        d = dict(src_dict)
        mode = check_number_routing_step_rules_item_mode(d.pop("mode"))




        route_type = check_number_routing_step_rules_item_route_type(d.pop("routeType"))




        states = cast(list[str], d.pop("states", UNSET))


        molis = cast(list[str], d.pop("molis", UNSET))


        szus = cast(list[str], d.pop("szus", UNSET))


        def _parse_route_target(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        route_target = _parse_route_target(d.pop("routeTarget", UNSET))


        def _parse_disconnect_response(data: object) -> None | NumberRoutingStepRulesItemDisconnectResponseType1 | NumberRoutingStepRulesItemDisconnectResponseType2Type1 | NumberRoutingStepRulesItemDisconnectResponseType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                disconnect_response_type_1 = check_number_routing_step_rules_item_disconnect_response_type_1(data)



                return disconnect_response_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                disconnect_response_type_2_type_1 = check_number_routing_step_rules_item_disconnect_response_type_2_type_1(data)



                return disconnect_response_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                disconnect_response_type_3_type_1 = check_number_routing_step_rules_item_disconnect_response_type_3_type_1(data)



                return disconnect_response_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | NumberRoutingStepRulesItemDisconnectResponseType1 | NumberRoutingStepRulesItemDisconnectResponseType2Type1 | NumberRoutingStepRulesItemDisconnectResponseType3Type1 | Unset, data)

        disconnect_response = _parse_disconnect_response(d.pop("disconnectResponse", UNSET))


        def _parse_redirect_caller_id(data: object) -> None | NumberRoutingStepRulesItemRedirectCallerIdType1 | NumberRoutingStepRulesItemRedirectCallerIdType2Type1 | NumberRoutingStepRulesItemRedirectCallerIdType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                redirect_caller_id_type_1 = check_number_routing_step_rules_item_redirect_caller_id_type_1(data)



                return redirect_caller_id_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                redirect_caller_id_type_2_type_1 = check_number_routing_step_rules_item_redirect_caller_id_type_2_type_1(data)



                return redirect_caller_id_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                redirect_caller_id_type_3_type_1 = check_number_routing_step_rules_item_redirect_caller_id_type_3_type_1(data)



                return redirect_caller_id_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | NumberRoutingStepRulesItemRedirectCallerIdType1 | NumberRoutingStepRulesItemRedirectCallerIdType2Type1 | NumberRoutingStepRulesItemRedirectCallerIdType3Type1 | Unset, data)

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


        number_routing_step_rules_item = cls(
            mode=mode,
            route_type=route_type,
            states=states,
            molis=molis,
            szus=szus,
            route_target=route_target,
            disconnect_response=disconnect_response,
            redirect_caller_id=redirect_caller_id,
            label=label,
            voicemail_box=voicemail_box,
            sip_agent=sip_agent,
        )


        number_routing_step_rules_item.additional_properties = d
        return number_routing_step_rules_item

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
