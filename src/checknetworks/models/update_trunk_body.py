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
from ..models.trunk_number_format import check_trunk_number_format
from ..models.trunk_number_format import TrunkNumberFormat
from ..models.update_trunk_body_country_type_1 import check_update_trunk_body_country_type_1
from ..models.update_trunk_body_country_type_1 import UpdateTrunkBodyCountryType1
from ..models.update_trunk_body_country_type_2_type_1 import check_update_trunk_body_country_type_2_type_1
from ..models.update_trunk_body_country_type_2_type_1 import UpdateTrunkBodyCountryType2Type1
from ..models.update_trunk_body_country_type_3_type_1 import check_update_trunk_body_country_type_3_type_1
from ..models.update_trunk_body_country_type_3_type_1 import UpdateTrunkBodyCountryType3Type1
from ..models.update_trunk_body_default_state_type_1 import check_update_trunk_body_default_state_type_1
from ..models.update_trunk_body_default_state_type_1 import UpdateTrunkBodyDefaultStateType1
from ..models.update_trunk_body_default_state_type_2_type_1 import check_update_trunk_body_default_state_type_2_type_1
from ..models.update_trunk_body_default_state_type_2_type_1 import UpdateTrunkBodyDefaultStateType2Type1
from ..models.update_trunk_body_default_state_type_3_type_1 import check_update_trunk_body_default_state_type_3_type_1
from ..models.update_trunk_body_default_state_type_3_type_1 import UpdateTrunkBodyDefaultStateType3Type1
from ..models.update_trunk_body_media_location_from import check_update_trunk_body_media_location_from
from ..models.update_trunk_body_media_location_from import UpdateTrunkBodyMediaLocationFrom
from ..models.update_trunk_body_type import check_update_trunk_body_type
from ..models.update_trunk_body_type import UpdateTrunkBodyType
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.metadata import Metadata





T = TypeVar("T", bound="UpdateTrunkBody")



@_attrs_define
class UpdateTrunkBody:
    """ Check Networks manages `cpsLimit` and `faxEnabled`. A request that sends either is refused.

        Attributes:
            name (str | Unset):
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
            description (None | str | Unset): Your free-text notes on the trunk, up to 500 characters. Null clears them.
            type_ (UpdateTrunkBodyType | Unset): The trunk's billing plan. Leave it out to keep the plan. Moving onto
                `ultimate` requires `channels`. Each channel is a recurring charge, so we never assume a count for you.
            channels (int | None | Unset): Maximum concurrent calls on this trunk. On `ultimate`, it is the number of billed
                channels. Changing it is an upgrade or a downgrade, as described above. Leave it out to keep the count. On
                `payg`, it is a concurrency ceiling only, with no billing effect. On `payg`, null removes the trunk's own
                ceiling, so only your account-wide limit applies, and `0` allows no calls at all, in or out, until you raise it.
                000 always connects. An `ultimate` trunk needs at least 1, and never takes null.
            max_inbound (int | None | Unset): Maximum concurrent inbound calls. Null removes the limit, so inbound calls
                share `channels`. `0` delivers none. More than the trunk's `channels`, after this request's change, is a 422; a
                downgrade that waits for the next billing cycle counts at today's `channels`. Lowering `channels` below it
                lowers it too.
            max_outbound (int | None | Unset): Maximum concurrent outbound calls, under the rules of `maxInbound`. `0`
                allows none, though 000 always connects.
            max_international (int | None | Unset): Maximum concurrent international calls. Send null to remove the trunk's
                own limit. It applies only to a trunk that may call internationally. A limit sent while `International` is not
                among the calling permissions, after this request's change, is refused with a 422. Removing `International`
                clears the limit.
            calling_permissions (list[CallingPermission] | Unset): The trunk's call barring. It is the calling-permission
                classes the trunk may dial, and it replaces the current list. Remove `International` to cut international
                calling in one call. 000 and freecall are never barred. `AUEmergency` and `AUFreecall` stay on whether you send
                them or not. The answer's `callingPermissionsKept` names any this list left out.
            default_state (None | Unset | UpdateTrunkBodyDefaultStateType1 | UpdateTrunkBodyDefaultStateType2Type1 |
                UpdateTrunkBodyDefaultStateType3Type1): The trunk's default state; null clears it.
            country (None | Unset | UpdateTrunkBodyCountryType1 | UpdateTrunkBodyCountryType2Type1 |
                UpdateTrunkBodyCountryType3Type1): The trunk's country, which is set when it is created. Send it only as the
                trunk has it; any other country is a 422.
            media_location_from (UpdateTrunkBodyMediaLocationFrom | Unset): Where a call's location is taken from to choose
                the media server that carries its audio: `trunk` for the trunk's default state first, `caller` for the caller's
                address first. It has no effect until Check Networks carries customer call audio on media nodes.
            default_caller_id (str | Unset): Default outbound caller ID. It is a number on your account, or one approved
                through `POST /caller-id-authorisations`. Send digits, which may include `+` and spaces. Any other number is a
                422 with the code `caller_id_authorisation_required`. The change is in the trunk's history with its before and
                after values.
            force_outbound_cli (bool | Unset): Present `defaultCallerId` on every outbound call, whatever caller ID the PBX
                sends. The caller ID must pass the same checks as `defaultCallerId`.
            force_private_cli (bool | Unset): Force all outbound calls to present as Private/Anonymous.
            recording_enabled (bool | Unset): `true` orders call recording, for a monthly charge per trunk. `false` cancels
                it, and recordings already made are kept. Every call is recorded, with no announcement. You are responsible for
                telling your callers that calls may be recorded. Turning it on needs `acknowledgeRecording: true` and an account
                that may place orders.
            acknowledge_recording (bool | Unset): With `recordingEnabled: true` on a trunk without recording, this confirms
                that you accept the monthly recording charge and are responsible for telling your callers. Without it the
                request answers `422` `charge_acknowledgement_required`, with `error.consent` and `error.charge`. A credit hold
                answers `422` and nothing is ordered. You do not need it to turn recording off. Default: False.
            recording_retention (RecordingRetention | Unset): How long the service's call recordings are kept before they
                are deleted. `standard` keeps them for 90 days, at no charge. `1y`, `2y` and `7y` keep them for 1, 2 or 7 years,
                each a monthly add-on at your price book's price. A longer period is offered once your price book prices it.
                Cancelling the service ends the add-on and puts the period back to `standard`. Example: standard.
            allowed_countries (list[str] | None | Unset): This trunk's own list of countries it may call, as ISO 3166
                alpha-2 codes. The United Kingdom is `GB`. `null` drops the override, so the trunk follows your account's list
                again, which Get Allowed Countries returns. The list applies when `International` is in `callingPermissions`.
                Calls to Australia and New Zealand follow their own permissions. High-risk destinations stay blocked, and 000
                always connects.
            daily_spend_cap_ex_gst (None | str | Unset): The most this trunk's outbound calls may cost in a day, ex GST, as
                a dollar string. At the cap, its new outbound calls stop until midnight Brisbane time. Calls already up carry
                on. Spend counts a call when it ends. A cap at or below `spendTodayExGst` holds the trunk at once, and `"0.00"`
                does too. The answer then reads `spendCapHeld: true`. Raising the cap above `spendTodayExGst` resumes calls at
                once. `null` removes the cap. 000 always connects. Example: 50.00.
            international_daily_spend_cap_ex_gst (None | str | Unset): The most this trunk's international calls may cost in
                a day, ex GST, as a dollar string. It works as `dailySpendCapExGst` does, on international calls alone, and both
                caps apply. At the cap the answer reads `internationalSpendCapHeld: true` and only international calls stop.
                `null` removes the cap. It needs `International` among the calling permissions, after this request's change;
                otherwise it is a 422. Removing `International` clears it. Example: 20.00.
            called_number_format (TrunkNumberFormat | Unset): How an Australian number is written on calls delivered to a
                trunk. `national` is `0` plus the national number (`0755501234`). `international` is the international number
                with a plus (`+61755501234`). `internationalDigits` is the international digits only, with no plus
                (`61755501234`). Example: international.
            caller_number_format (TrunkNumberFormat | Unset): How an Australian number is written on calls delivered to a
                trunk. `national` is `0` plus the national number (`0755501234`). `international` is the international number
                with a plus (`+61755501234`). `internationalDigits` is the international digits only, with no plus
                (`61755501234`). Example: international.
     """

    name: str | Unset = UNSET
    external_ref: None | str | Unset = UNSET
    metadata: Metadata | None | Unset = UNSET
    description: None | str | Unset = UNSET
    type_: UpdateTrunkBodyType | Unset = UNSET
    channels: int | None | Unset = UNSET
    max_inbound: int | None | Unset = UNSET
    max_outbound: int | None | Unset = UNSET
    max_international: int | None | Unset = UNSET
    calling_permissions: list[CallingPermission] | Unset = UNSET
    default_state: None | Unset | UpdateTrunkBodyDefaultStateType1 | UpdateTrunkBodyDefaultStateType2Type1 | UpdateTrunkBodyDefaultStateType3Type1 = UNSET
    country: None | Unset | UpdateTrunkBodyCountryType1 | UpdateTrunkBodyCountryType2Type1 | UpdateTrunkBodyCountryType3Type1 = UNSET
    media_location_from: UpdateTrunkBodyMediaLocationFrom | Unset = UNSET
    default_caller_id: str | Unset = UNSET
    force_outbound_cli: bool | Unset = UNSET
    force_private_cli: bool | Unset = UNSET
    recording_enabled: bool | Unset = UNSET
    acknowledge_recording: bool | Unset = False
    recording_retention: RecordingRetention | Unset = UNSET
    allowed_countries: list[str] | None | Unset = UNSET
    daily_spend_cap_ex_gst: None | str | Unset = UNSET
    international_daily_spend_cap_ex_gst: None | str | Unset = UNSET
    called_number_format: TrunkNumberFormat | Unset = UNSET
    caller_number_format: TrunkNumberFormat | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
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

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        channels: int | None | Unset
        if isinstance(self.channels, Unset):
            channels = UNSET
        else:
            channels = self.channels

        max_inbound: int | None | Unset
        if isinstance(self.max_inbound, Unset):
            max_inbound = UNSET
        else:
            max_inbound = self.max_inbound

        max_outbound: int | None | Unset
        if isinstance(self.max_outbound, Unset):
            max_outbound = UNSET
        else:
            max_outbound = self.max_outbound

        max_international: int | None | Unset
        if isinstance(self.max_international, Unset):
            max_international = UNSET
        else:
            max_international = self.max_international

        calling_permissions: list[str] | Unset = UNSET
        if not isinstance(self.calling_permissions, Unset):
            calling_permissions = []
            for calling_permissions_item_data in self.calling_permissions:
                calling_permissions_item: str = calling_permissions_item_data
                calling_permissions.append(calling_permissions_item)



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

        country: None | str | Unset
        if isinstance(self.country, Unset):
            country = UNSET
        elif isinstance(self.country, str):
            country = self.country
        elif isinstance(self.country, str):
            country = self.country
        elif isinstance(self.country, str):
            country = self.country
        else:
            country = self.country

        media_location_from: str | Unset = UNSET
        if not isinstance(self.media_location_from, Unset):
            media_location_from = self.media_location_from


        default_caller_id = self.default_caller_id

        force_outbound_cli = self.force_outbound_cli

        force_private_cli = self.force_private_cli

        recording_enabled = self.recording_enabled

        acknowledge_recording = self.acknowledge_recording

        recording_retention: str | Unset = UNSET
        if not isinstance(self.recording_retention, Unset):
            recording_retention = self.recording_retention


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

        called_number_format: str | Unset = UNSET
        if not isinstance(self.called_number_format, Unset):
            called_number_format = self.called_number_format


        caller_number_format: str | Unset = UNSET
        if not isinstance(self.caller_number_format, Unset):
            caller_number_format = self.caller_number_format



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
        if description is not UNSET:
            field_dict["description"] = description
        if type_ is not UNSET:
            field_dict["type"] = type_
        if channels is not UNSET:
            field_dict["channels"] = channels
        if max_inbound is not UNSET:
            field_dict["maxInbound"] = max_inbound
        if max_outbound is not UNSET:
            field_dict["maxOutbound"] = max_outbound
        if max_international is not UNSET:
            field_dict["maxInternational"] = max_international
        if calling_permissions is not UNSET:
            field_dict["callingPermissions"] = calling_permissions
        if default_state is not UNSET:
            field_dict["defaultState"] = default_state
        if country is not UNSET:
            field_dict["country"] = country
        if media_location_from is not UNSET:
            field_dict["mediaLocationFrom"] = media_location_from
        if default_caller_id is not UNSET:
            field_dict["defaultCallerId"] = default_caller_id
        if force_outbound_cli is not UNSET:
            field_dict["forceOutboundCli"] = force_outbound_cli
        if force_private_cli is not UNSET:
            field_dict["forcePrivateCli"] = force_private_cli
        if recording_enabled is not UNSET:
            field_dict["recordingEnabled"] = recording_enabled
        if acknowledge_recording is not UNSET:
            field_dict["acknowledgeRecording"] = acknowledge_recording
        if recording_retention is not UNSET:
            field_dict["recordingRetention"] = recording_retention
        if allowed_countries is not UNSET:
            field_dict["allowedCountries"] = allowed_countries
        if daily_spend_cap_ex_gst is not UNSET:
            field_dict["dailySpendCapExGst"] = daily_spend_cap_ex_gst
        if international_daily_spend_cap_ex_gst is not UNSET:
            field_dict["internationalDailySpendCapExGst"] = international_daily_spend_cap_ex_gst
        if called_number_format is not UNSET:
            field_dict["calledNumberFormat"] = called_number_format
        if caller_number_format is not UNSET:
            field_dict["callerNumberFormat"] = caller_number_format

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        name = d.pop("name", UNSET)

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


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        _type_ = d.pop("type", UNSET)
        type_: UpdateTrunkBodyType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_update_trunk_body_type(_type_)




        def _parse_channels(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        channels = _parse_channels(d.pop("channels", UNSET))


        def _parse_max_inbound(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_inbound = _parse_max_inbound(d.pop("maxInbound", UNSET))


        def _parse_max_outbound(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_outbound = _parse_max_outbound(d.pop("maxOutbound", UNSET))


        def _parse_max_international(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_international = _parse_max_international(d.pop("maxInternational", UNSET))


        _calling_permissions = d.pop("callingPermissions", UNSET)
        calling_permissions: list[CallingPermission] | Unset = UNSET
        if _calling_permissions is not UNSET:
            calling_permissions = []
            for calling_permissions_item_data in _calling_permissions:
                calling_permissions_item = check_calling_permission(calling_permissions_item_data)



                calling_permissions.append(calling_permissions_item)


        def _parse_default_state(data: object) -> None | Unset | UpdateTrunkBodyDefaultStateType1 | UpdateTrunkBodyDefaultStateType2Type1 | UpdateTrunkBodyDefaultStateType3Type1:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                default_state_type_1 = check_update_trunk_body_default_state_type_1(data)



                return default_state_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                default_state_type_2_type_1 = check_update_trunk_body_default_state_type_2_type_1(data)



                return default_state_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                default_state_type_3_type_1 = check_update_trunk_body_default_state_type_3_type_1(data)



                return default_state_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateTrunkBodyDefaultStateType1 | UpdateTrunkBodyDefaultStateType2Type1 | UpdateTrunkBodyDefaultStateType3Type1, data)

        default_state = _parse_default_state(d.pop("defaultState", UNSET))


        def _parse_country(data: object) -> None | Unset | UpdateTrunkBodyCountryType1 | UpdateTrunkBodyCountryType2Type1 | UpdateTrunkBodyCountryType3Type1:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                country_type_1 = check_update_trunk_body_country_type_1(data)



                return country_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                country_type_2_type_1 = check_update_trunk_body_country_type_2_type_1(data)



                return country_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                country_type_3_type_1 = check_update_trunk_body_country_type_3_type_1(data)



                return country_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateTrunkBodyCountryType1 | UpdateTrunkBodyCountryType2Type1 | UpdateTrunkBodyCountryType3Type1, data)

        country = _parse_country(d.pop("country", UNSET))


        _media_location_from = d.pop("mediaLocationFrom", UNSET)
        media_location_from: UpdateTrunkBodyMediaLocationFrom | Unset
        if isinstance(_media_location_from,  Unset):
            media_location_from = UNSET
        else:
            media_location_from = check_update_trunk_body_media_location_from(_media_location_from)




        default_caller_id = d.pop("defaultCallerId", UNSET)

        force_outbound_cli = d.pop("forceOutboundCli", UNSET)

        force_private_cli = d.pop("forcePrivateCli", UNSET)

        recording_enabled = d.pop("recordingEnabled", UNSET)

        acknowledge_recording = d.pop("acknowledgeRecording", UNSET)

        _recording_retention = d.pop("recordingRetention", UNSET)
        recording_retention: RecordingRetention | Unset
        if isinstance(_recording_retention,  Unset):
            recording_retention = UNSET
        else:
            recording_retention = check_recording_retention(_recording_retention)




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


        _called_number_format = d.pop("calledNumberFormat", UNSET)
        called_number_format: TrunkNumberFormat | Unset
        if isinstance(_called_number_format,  Unset):
            called_number_format = UNSET
        else:
            called_number_format = check_trunk_number_format(_called_number_format)




        _caller_number_format = d.pop("callerNumberFormat", UNSET)
        caller_number_format: TrunkNumberFormat | Unset
        if isinstance(_caller_number_format,  Unset):
            caller_number_format = UNSET
        else:
            caller_number_format = check_trunk_number_format(_caller_number_format)




        update_trunk_body = cls(
            name=name,
            external_ref=external_ref,
            metadata=metadata,
            description=description,
            type_=type_,
            channels=channels,
            max_inbound=max_inbound,
            max_outbound=max_outbound,
            max_international=max_international,
            calling_permissions=calling_permissions,
            default_state=default_state,
            country=country,
            media_location_from=media_location_from,
            default_caller_id=default_caller_id,
            force_outbound_cli=force_outbound_cli,
            force_private_cli=force_private_cli,
            recording_enabled=recording_enabled,
            acknowledge_recording=acknowledge_recording,
            recording_retention=recording_retention,
            allowed_countries=allowed_countries,
            daily_spend_cap_ex_gst=daily_spend_cap_ex_gst,
            international_daily_spend_cap_ex_gst=international_daily_spend_cap_ex_gst,
            called_number_format=called_number_format,
            caller_number_format=caller_number_format,
        )


        update_trunk_body.additional_properties = d
        return update_trunk_body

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
