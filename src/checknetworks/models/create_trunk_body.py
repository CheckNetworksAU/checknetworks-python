from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.calling_permission import CallingPermission
from ..models.calling_permission import check_calling_permission
from ..models.create_trunk_body_default_state_type_1 import check_create_trunk_body_default_state_type_1
from ..models.create_trunk_body_default_state_type_1 import CreateTrunkBodyDefaultStateType1
from ..models.create_trunk_body_default_state_type_2_type_1 import check_create_trunk_body_default_state_type_2_type_1
from ..models.create_trunk_body_default_state_type_2_type_1 import CreateTrunkBodyDefaultStateType2Type1
from ..models.create_trunk_body_default_state_type_3_type_1 import check_create_trunk_body_default_state_type_3_type_1
from ..models.create_trunk_body_default_state_type_3_type_1 import CreateTrunkBodyDefaultStateType3Type1
from ..models.create_trunk_body_type import check_create_trunk_body_type
from ..models.create_trunk_body_type import CreateTrunkBodyType
from ..models.trunk_number_format import check_trunk_number_format
from ..models.trunk_number_format import TrunkNumberFormat
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.metadata import Metadata





T = TypeVar("T", bound="CreateTrunkBody")



@_attrs_define
class CreateTrunkBody:
    """ `sipUsername`, `sipDomain`, `cpsLimit` and `faxEnabled` are set by Check Networks; a request that sends any of them
    is refused.

        Attributes:
            name (str): A friendly name for this trunk. Example: Head Office Trunk.
            default_caller_id (str): Default outbound caller ID. It is a number on your account with an emergency address
                linked, or one approved through `POST /caller-id-authorisations`. Send digits, which may include `+` and spaces.
                Any other number is a 422 with the code `caller_id_authorisation_required`.
            external_ref (None | str | Unset): Your own reference for this object, such as your customer or job id. It saves
                you keeping a map from our ids to yours. It can be up to 64 letters, digits, `_`, `.` or `-`. It is unique on
                your account for each kind of object. Two trunks cannot share one, but a trunk and a ticket can, and so can a
                trunk and a VPN user. Trunks, residential lines and Teams Direct Routing services count as one kind, so a trunk
                and a line cannot share one either. A port in takes one too, kept for the port. The list's `externalRef` filter
                matches it exactly. Set it on create or with PATCH, on create only for a port in, or on an SMS sender request
                when you ask for the sender. Send null to clear it. Null when none is set. Example: CUST-1042.
            metadata (Metadata | None | Unset): Your own key-value pairs, as `Metadata` describes them. The map you send
                replaces the one we hold. `{}` or null clears it.
            description (None | str | Unset): An optional description for this trunk.
            type_ (CreateTrunkBodyType | Unset): The plan to provision on. It is `payg` when you leave it out. On
                `ultimate`, each channel is a recurring billed assignment. On `payg`, outbound calls are metered per use.
                Default: 'payg'.
            channels (int | Unset): Maximum concurrent calls on this trunk. On `ultimate`, it is required and is also the
                number of channels billed. On `payg`, it is a ceiling and defaults to 5.
            max_international (int | Unset): Maximum concurrent international calls. It applies only to a trunk that may
                call internationally. A limit sent without `International` in `callingPermissions` is refused with a 422.
            calling_permissions (list[CallingPermission] | Unset): The calling-permission classes to enable. If you leave it
                out, you get `AUNational`, `AUMobile` and `AU13`. `AUEmergency` and `AUFreecall` are always on. You can send
                them, as a fetched trunk lists them. You cannot leave them out.
            force_outbound_cli (bool | Unset): Present `defaultCallerId` on every outbound call, whatever caller ID the PBX
                sends. Default: False.
            force_private_cli (bool | Unset): Present every outbound call as Private, whatever the PBX sends. Default:
                False.
            default_state (CreateTrunkBodyDefaultStateType1 | CreateTrunkBodyDefaultStateType2Type1 |
                CreateTrunkBodyDefaultStateType3Type1 | None | Unset): The trunk's default state, for 8-digit local dialling.
                Leave it out, or send null, for none.
            recording_enabled (bool | Unset): Order call recording with the trunk, for a monthly charge per trunk. Every
                call is recorded, with no announcement. You are responsible for telling your callers that calls may be recorded.
                It needs `acknowledgeRecording: true` and an account that may place orders. Default: False.
            acknowledge_recording (bool | Unset): With `recordingEnabled: true`, this confirms that you accept the monthly
                recording charge and are responsible for telling your callers. Without it the request answers `422`
                `charge_acknowledgement_required`. The error carries `error.consent`, the text you are agreeing to, and
                `error.charge`, the monthly price. We keep the acknowledgement on the trunk's history with the API key that sent
                it. A credit hold or a suspended account answers `422` and nothing is ordered. Default: False.
            end_user (None | str | Unset): The end user this trunk is for, by its public number. The trunk's calls are
                billed to that end user. It must be one of your end users, and not archived. Any other number is a 422. Leave it
                out, or send null, to make the trunk your own. Example: 100042.
            allowed_countries (list[str] | None | Unset): The trunk's own list of countries it may call, as ISO 3166 alpha-2
                codes. If you leave it out or send null, the new trunk follows your account's list, which Get Allowed Countries
                returns. It follows later changes to that list too.
            daily_spend_cap_ex_gst (None | str | Unset): The most the trunk's outbound calls may cost in a day, ex GST, as a
                dollar string. If you leave it out or send null, there is no cap. 000 always connects. Example: 50.00.
            called_number_format (TrunkNumberFormat | Unset): How an Australian number is written on calls delivered to a
                trunk. `national` is `0` plus the national number (`0755501234`). `international` is the international number
                with a plus (`+61755501234`). `internationalDigits` is the international digits only, with no plus
                (`61755501234`). Example: international.
            caller_number_format (TrunkNumberFormat | Unset): How an Australian number is written on calls delivered to a
                trunk. `national` is `0` plus the national number (`0755501234`). `international` is the international number
                with a plus (`+61755501234`). `internationalDigits` is the international digits only, with no plus
                (`61755501234`). Example: international.
            bundle_id (None | Unset | UUID): An open bundle to add the trunk to, as a draft, by the `id` `POST /bundles`
                returned. We set it up when the bundle is submitted. A value that is not a uuid, or a bundle that has been
                submitted or is not yours, is a 422. Null, or leaving it out, sets the trunk up now.
     """

    name: str
    default_caller_id: str
    external_ref: None | str | Unset = UNSET
    metadata: Metadata | None | Unset = UNSET
    description: None | str | Unset = UNSET
    type_: CreateTrunkBodyType | Unset = 'payg'
    channels: int | Unset = UNSET
    max_international: int | Unset = UNSET
    calling_permissions: list[CallingPermission] | Unset = UNSET
    force_outbound_cli: bool | Unset = False
    force_private_cli: bool | Unset = False
    default_state: CreateTrunkBodyDefaultStateType1 | CreateTrunkBodyDefaultStateType2Type1 | CreateTrunkBodyDefaultStateType3Type1 | None | Unset = UNSET
    recording_enabled: bool | Unset = False
    acknowledge_recording: bool | Unset = False
    end_user: None | str | Unset = UNSET
    allowed_countries: list[str] | None | Unset = UNSET
    daily_spend_cap_ex_gst: None | str | Unset = UNSET
    called_number_format: TrunkNumberFormat | Unset = UNSET
    caller_number_format: TrunkNumberFormat | Unset = UNSET
    bundle_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        name = self.name

        default_caller_id = self.default_caller_id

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


        channels = self.channels

        max_international = self.max_international

        calling_permissions: list[str] | Unset = UNSET
        if not isinstance(self.calling_permissions, Unset):
            calling_permissions = []
            for calling_permissions_item_data in self.calling_permissions:
                calling_permissions_item: str = calling_permissions_item_data
                calling_permissions.append(calling_permissions_item)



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

        recording_enabled = self.recording_enabled

        acknowledge_recording = self.acknowledge_recording

        end_user: None | str | Unset
        if isinstance(self.end_user, Unset):
            end_user = UNSET
        else:
            end_user = self.end_user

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

        called_number_format: str | Unset = UNSET
        if not isinstance(self.called_number_format, Unset):
            called_number_format = self.called_number_format


        caller_number_format: str | Unset = UNSET
        if not isinstance(self.caller_number_format, Unset):
            caller_number_format = self.caller_number_format


        bundle_id: None | str | Unset
        if isinstance(self.bundle_id, Unset):
            bundle_id = UNSET
        elif isinstance(self.bundle_id, UUID):
            bundle_id = str(self.bundle_id)
        else:
            bundle_id = self.bundle_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "defaultCallerId": default_caller_id,
        })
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
        if max_international is not UNSET:
            field_dict["maxInternational"] = max_international
        if calling_permissions is not UNSET:
            field_dict["callingPermissions"] = calling_permissions
        if force_outbound_cli is not UNSET:
            field_dict["forceOutboundCli"] = force_outbound_cli
        if force_private_cli is not UNSET:
            field_dict["forcePrivateCli"] = force_private_cli
        if default_state is not UNSET:
            field_dict["defaultState"] = default_state
        if recording_enabled is not UNSET:
            field_dict["recordingEnabled"] = recording_enabled
        if acknowledge_recording is not UNSET:
            field_dict["acknowledgeRecording"] = acknowledge_recording
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if allowed_countries is not UNSET:
            field_dict["allowedCountries"] = allowed_countries
        if daily_spend_cap_ex_gst is not UNSET:
            field_dict["dailySpendCapExGst"] = daily_spend_cap_ex_gst
        if called_number_format is not UNSET:
            field_dict["calledNumberFormat"] = called_number_format
        if caller_number_format is not UNSET:
            field_dict["callerNumberFormat"] = caller_number_format
        if bundle_id is not UNSET:
            field_dict["bundleId"] = bundle_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        name = d.pop("name")

        default_caller_id = d.pop("defaultCallerId")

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
        type_: CreateTrunkBodyType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_create_trunk_body_type(_type_)




        channels = d.pop("channels", UNSET)

        max_international = d.pop("maxInternational", UNSET)

        _calling_permissions = d.pop("callingPermissions", UNSET)
        calling_permissions: list[CallingPermission] | Unset = UNSET
        if _calling_permissions is not UNSET:
            calling_permissions = []
            for calling_permissions_item_data in _calling_permissions:
                calling_permissions_item = check_calling_permission(calling_permissions_item_data)



                calling_permissions.append(calling_permissions_item)


        force_outbound_cli = d.pop("forceOutboundCli", UNSET)

        force_private_cli = d.pop("forcePrivateCli", UNSET)

        def _parse_default_state(data: object) -> CreateTrunkBodyDefaultStateType1 | CreateTrunkBodyDefaultStateType2Type1 | CreateTrunkBodyDefaultStateType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                default_state_type_1 = check_create_trunk_body_default_state_type_1(data)



                return default_state_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                default_state_type_2_type_1 = check_create_trunk_body_default_state_type_2_type_1(data)



                return default_state_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                default_state_type_3_type_1 = check_create_trunk_body_default_state_type_3_type_1(data)



                return default_state_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateTrunkBodyDefaultStateType1 | CreateTrunkBodyDefaultStateType2Type1 | CreateTrunkBodyDefaultStateType3Type1 | None | Unset, data)

        default_state = _parse_default_state(d.pop("defaultState", UNSET))


        recording_enabled = d.pop("recordingEnabled", UNSET)

        acknowledge_recording = d.pop("acknowledgeRecording", UNSET)

        def _parse_end_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user = _parse_end_user(d.pop("endUser", UNSET))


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




        def _parse_bundle_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                bundle_id_type_0 = UUID(data)



                return bundle_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        bundle_id = _parse_bundle_id(d.pop("bundleId", UNSET))


        create_trunk_body = cls(
            name=name,
            default_caller_id=default_caller_id,
            external_ref=external_ref,
            metadata=metadata,
            description=description,
            type_=type_,
            channels=channels,
            max_international=max_international,
            calling_permissions=calling_permissions,
            force_outbound_cli=force_outbound_cli,
            force_private_cli=force_private_cli,
            default_state=default_state,
            recording_enabled=recording_enabled,
            acknowledge_recording=acknowledge_recording,
            end_user=end_user,
            allowed_countries=allowed_countries,
            daily_spend_cap_ex_gst=daily_spend_cap_ex_gst,
            called_number_format=called_number_format,
            caller_number_format=caller_number_format,
            bundle_id=bundle_id,
        )


        create_trunk_body.additional_properties = d
        return create_trunk_body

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
