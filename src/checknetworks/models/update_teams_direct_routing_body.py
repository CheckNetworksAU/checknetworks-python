from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.calling_permission import CallingPermission
from ..models.calling_permission import check_calling_permission
from ..models.recording_retention import check_recording_retention
from ..models.recording_retention import RecordingRetention
from ..models.update_teams_direct_routing_body_default_state_type_1 import check_update_teams_direct_routing_body_default_state_type_1
from ..models.update_teams_direct_routing_body_default_state_type_1 import UpdateTeamsDirectRoutingBodyDefaultStateType1
from ..models.update_teams_direct_routing_body_default_state_type_2_type_1 import check_update_teams_direct_routing_body_default_state_type_2_type_1
from ..models.update_teams_direct_routing_body_default_state_type_2_type_1 import UpdateTeamsDirectRoutingBodyDefaultStateType2Type1
from ..models.update_teams_direct_routing_body_default_state_type_3_type_1 import check_update_teams_direct_routing_body_default_state_type_3_type_1
from ..models.update_teams_direct_routing_body_default_state_type_3_type_1 import UpdateTeamsDirectRoutingBodyDefaultStateType3Type1
from ..models.update_teams_direct_routing_body_forward_caller_id import check_update_teams_direct_routing_body_forward_caller_id
from ..models.update_teams_direct_routing_body_forward_caller_id import UpdateTeamsDirectRoutingBodyForwardCallerId
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.metadata import Metadata





T = TypeVar("T", bound="UpdateTeamsDirectRoutingBody")



@_attrs_define
class UpdateTeamsDirectRoutingBody:
    """ 
        Attributes:
            name (None | str | Unset): The service's name. Null clears it, and the service then shows by its handle.
            external_ref (None | str | Unset): Your own reference for this object, such as your customer or job id. It saves
                you keeping a map from our ids to yours. It can be up to 64 letters, digits, `_`, `.` or `-`. It is unique on
                your account for each kind of object. Two trunks cannot share one, but a trunk and a ticket can, and so can a
                trunk and a VPN user. Trunks, residential lines, Teams Direct Routing services and Voice API applications count
                as one kind, so a trunk and a line cannot share one either. A port in takes one too, kept for the port. The
                list's `externalRef` filter matches it exactly. Set it on create or with PATCH, on create only for a port in, or
                on an SMS sender request when you ask for the sender. Send null to clear it. Null when none is set. Example:
                CUST-1042.
            metadata (Metadata | None | Unset): Your own key-value pairs, as `Metadata` describes them. The map you send
                replaces the one we hold. `{}` or null clears it.
            channels (int | Unset): The channel limit. Each channel is charged monthly. Example: 12.
            forward_caller_id (UpdateTeamsDirectRoutingBodyForwardCallerId | Unset): The caller ID on a call Teams forwards,
                or rings at the same time, to a number outside Teams. See `forwardCallerId` on the service.
            default_caller_id (str | Unset): Default outbound caller ID. It is a number on your account, or one approved
                through `POST /caller-id-authorisations`. Send digits, which may include `+` and spaces. Any other number is a
                422 with the code `caller_id_authorisation_required`. It can be changed but not cleared.
            force_outbound_cli (bool | Unset): Present `defaultCallerId` on every outbound call, whatever caller ID Teams
                sends. It needs a `defaultCallerId`.
            force_private_cli (bool | Unset): Force all outbound calls to present as Private/Anonymous.
            default_state (None | Unset | UpdateTeamsDirectRoutingBodyDefaultStateType1 |
                UpdateTeamsDirectRoutingBodyDefaultStateType2Type1 | UpdateTeamsDirectRoutingBodyDefaultStateType3Type1): The
                service's default state; null clears it.
            calling_permissions (list[CallingPermission] | Unset): The service's call barring. It is the calling-permission
                classes the service may dial, and it replaces the current list. 000 and freecall are never barred. `AUEmergency`
                and `AUFreecall` stay on whether you send them or not. The answer's `callingPermissionsKept` names any this list
                left out.
            max_international (int | None | Unset): Maximum concurrent international calls. Send null to remove the
                service's own limit. A limit sent while `International` is not among the calling permissions, after this
                request's change, is refused with a 422. Removing `International` clears the limit.
            allowed_countries (list[str] | None | Unset): This service's own list of countries it may call, as ISO 3166
                alpha-2 codes. `null` drops the override, so the service follows your account's list again. The list applies
                when `International` is in `callingPermissions`. High-risk destinations stay blocked, and 000 always connects.
            daily_spend_cap_ex_gst (None | str | Unset): The most this service's outbound calls may cost in a day, ex GST,
                as a dollar string. At the cap, its new outbound calls stop until midnight Brisbane time. A cap at or below
                `spendTodayExGst` holds the service at once. `null` removes the cap. 000 always connects. Example: 50.00.
            international_daily_spend_cap_ex_gst (None | str | Unset): The most this service's international calls may cost
                in a day, ex GST, as a dollar string. It works as `dailySpendCapExGst` does, on international calls alone, and
                both caps apply. At the cap the answer reads `internationalSpendCapHeld: true` and only international calls
                stop. `null` removes the cap. It needs `International` among the calling permissions, after this request's
                change; otherwise it is a 422. Removing `International` clears it. Example: 20.00.
            recording_enabled (bool | Unset): `true` orders call recording, for a monthly charge, as on a trunk. `false`
                cancels it, and recordings already made are kept. Every call is recorded, with no announcement. You are
                responsible for telling your callers that calls may be recorded. Turning it on needs `acknowledgeRecording:
                true` and an account that may place orders.
            acknowledge_recording (bool | Unset): With `recordingEnabled: true` on a service without recording, this
                confirms that you accept the monthly recording charge and are responsible for telling your callers. Without it
                the request answers `422` `charge_acknowledgement_required`, with `error.consent` and `error.charge`. You do not
                need it to turn recording off. Default: False.
            recording_retention (RecordingRetention | Unset): How long the service's call recordings are kept before they
                are deleted. `standard` keeps them for 90 days, at no charge. `1y`, `2y` and `7y` keep them for 1, 2 or 7 years,
                each a monthly add-on at your price book's price. A longer period is offered once your price book prices it.
                Cancelling the service ends the add-on and puts the period back to `standard`. Example: standard.
     """

    name: None | str | Unset = UNSET
    external_ref: None | str | Unset = UNSET
    metadata: Metadata | None | Unset = UNSET
    channels: int | Unset = UNSET
    forward_caller_id: UpdateTeamsDirectRoutingBodyForwardCallerId | Unset = UNSET
    default_caller_id: str | Unset = UNSET
    force_outbound_cli: bool | Unset = UNSET
    force_private_cli: bool | Unset = UNSET
    default_state: None | Unset | UpdateTeamsDirectRoutingBodyDefaultStateType1 | UpdateTeamsDirectRoutingBodyDefaultStateType2Type1 | UpdateTeamsDirectRoutingBodyDefaultStateType3Type1 = UNSET
    calling_permissions: list[CallingPermission] | Unset = UNSET
    max_international: int | None | Unset = UNSET
    allowed_countries: list[str] | None | Unset = UNSET
    daily_spend_cap_ex_gst: None | str | Unset = UNSET
    international_daily_spend_cap_ex_gst: None | str | Unset = UNSET
    recording_enabled: bool | Unset = UNSET
    acknowledge_recording: bool | Unset = False
    recording_retention: RecordingRetention | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        external_ref: None | str | Unset
        if isinstance(self.external_ref, Unset):
            external_ref = UNSET
        else:
            external_ref = self.external_ref

        metadata: dict[str, Any] | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, Metadata):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        channels = self.channels

        forward_caller_id: str | Unset = UNSET
        if not isinstance(self.forward_caller_id, Unset):
            forward_caller_id = self.forward_caller_id


        default_caller_id = self.default_caller_id

        force_outbound_cli = self.force_outbound_cli

        force_private_cli = self.force_private_cli

        default_state: None | str | Unset
        if isinstance(self.default_state, Unset):
            default_state = UNSET
        elif isinstance(self.default_state, str):
            default_state = self.default_state
        elif isinstance(self.default_state, str):
            default_state = self.default_state
        elif isinstance(self.default_state, str):
            default_state = self.default_state
        else:
            default_state = self.default_state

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

        international_daily_spend_cap_ex_gst: None | str | Unset
        if isinstance(self.international_daily_spend_cap_ex_gst, Unset):
            international_daily_spend_cap_ex_gst = UNSET
        else:
            international_daily_spend_cap_ex_gst = self.international_daily_spend_cap_ex_gst

        recording_enabled = self.recording_enabled

        acknowledge_recording = self.acknowledge_recording

        recording_retention: str | Unset = UNSET
        if not isinstance(self.recording_retention, Unset):
            recording_retention = self.recording_retention



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if channels is not UNSET:
            field_dict["channels"] = channels
        if forward_caller_id is not UNSET:
            field_dict["forwardCallerId"] = forward_caller_id
        if default_caller_id is not UNSET:
            field_dict["defaultCallerId"] = default_caller_id
        if force_outbound_cli is not UNSET:
            field_dict["forceOutboundCli"] = force_outbound_cli
        if force_private_cli is not UNSET:
            field_dict["forcePrivateCli"] = force_private_cli
        if default_state is not UNSET:
            field_dict["defaultState"] = default_state
        if calling_permissions is not UNSET:
            field_dict["callingPermissions"] = calling_permissions
        if max_international is not UNSET:
            field_dict["maxInternational"] = max_international
        if allowed_countries is not UNSET:
            field_dict["allowedCountries"] = allowed_countries
        if daily_spend_cap_ex_gst is not UNSET:
            field_dict["dailySpendCapExGst"] = daily_spend_cap_ex_gst
        if international_daily_spend_cap_ex_gst is not UNSET:
            field_dict["internationalDailySpendCapExGst"] = international_daily_spend_cap_ex_gst
        if recording_enabled is not UNSET:
            field_dict["recordingEnabled"] = recording_enabled
        if acknowledge_recording is not UNSET:
            field_dict["acknowledgeRecording"] = acknowledge_recording
        if recording_retention is not UNSET:
            field_dict["recordingRetention"] = recording_retention

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_external_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_ref = _parse_external_ref(d.pop("externalRef", UNSET))


        def _parse_metadata(data: object) -> Metadata | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_metadata_input_type_0 = Metadata.from_dict(data)



                return componentsschemas_metadata_input_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Metadata | None | Unset, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))


        channels = d.pop("channels", UNSET)

        _forward_caller_id = d.pop("forwardCallerId", UNSET)
        forward_caller_id: UpdateTeamsDirectRoutingBodyForwardCallerId | Unset
        if isinstance(_forward_caller_id,  Unset):
            forward_caller_id = UNSET
        else:
            forward_caller_id = check_update_teams_direct_routing_body_forward_caller_id(_forward_caller_id)




        default_caller_id = d.pop("defaultCallerId", UNSET)

        force_outbound_cli = d.pop("forceOutboundCli", UNSET)

        force_private_cli = d.pop("forcePrivateCli", UNSET)

        def _parse_default_state(data: object) -> None | Unset | UpdateTeamsDirectRoutingBodyDefaultStateType1 | UpdateTeamsDirectRoutingBodyDefaultStateType2Type1 | UpdateTeamsDirectRoutingBodyDefaultStateType3Type1:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                default_state_type_1 = check_update_teams_direct_routing_body_default_state_type_1(data)



                return default_state_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                default_state_type_2_type_1 = check_update_teams_direct_routing_body_default_state_type_2_type_1(data)



                return default_state_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                default_state_type_3_type_1 = check_update_teams_direct_routing_body_default_state_type_3_type_1(data)



                return default_state_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateTeamsDirectRoutingBodyDefaultStateType1 | UpdateTeamsDirectRoutingBodyDefaultStateType2Type1 | UpdateTeamsDirectRoutingBodyDefaultStateType3Type1, data)

        default_state = _parse_default_state(d.pop("defaultState", UNSET))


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


        def _parse_international_daily_spend_cap_ex_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        international_daily_spend_cap_ex_gst = _parse_international_daily_spend_cap_ex_gst(d.pop("internationalDailySpendCapExGst", UNSET))


        recording_enabled = d.pop("recordingEnabled", UNSET)

        acknowledge_recording = d.pop("acknowledgeRecording", UNSET)

        _recording_retention = d.pop("recordingRetention", UNSET)
        recording_retention: RecordingRetention | Unset
        if isinstance(_recording_retention,  Unset):
            recording_retention = UNSET
        else:
            recording_retention = check_recording_retention(_recording_retention)




        update_teams_direct_routing_body = cls(
            name=name,
            external_ref=external_ref,
            metadata=metadata,
            channels=channels,
            forward_caller_id=forward_caller_id,
            default_caller_id=default_caller_id,
            force_outbound_cli=force_outbound_cli,
            force_private_cli=force_private_cli,
            default_state=default_state,
            calling_permissions=calling_permissions,
            max_international=max_international,
            allowed_countries=allowed_countries,
            daily_spend_cap_ex_gst=daily_spend_cap_ex_gst,
            international_daily_spend_cap_ex_gst=international_daily_spend_cap_ex_gst,
            recording_enabled=recording_enabled,
            acknowledge_recording=acknowledge_recording,
            recording_retention=recording_retention,
        )


        update_teams_direct_routing_body.additional_properties = d
        return update_teams_direct_routing_body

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
