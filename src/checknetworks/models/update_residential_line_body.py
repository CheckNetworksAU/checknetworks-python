from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_residential_line_body_default_state_type_1 import check_update_residential_line_body_default_state_type_1
from ..models.update_residential_line_body_default_state_type_1 import UpdateResidentialLineBodyDefaultStateType1
from ..models.update_residential_line_body_default_state_type_2_type_1 import check_update_residential_line_body_default_state_type_2_type_1
from ..models.update_residential_line_body_default_state_type_2_type_1 import UpdateResidentialLineBodyDefaultStateType2Type1
from ..models.update_residential_line_body_default_state_type_3_type_1 import check_update_residential_line_body_default_state_type_3_type_1
from ..models.update_residential_line_body_default_state_type_3_type_1 import UpdateResidentialLineBodyDefaultStateType3Type1
from ..models.update_residential_line_body_plan import check_update_residential_line_body_plan
from ..models.update_residential_line_body_plan import UpdateResidentialLineBodyPlan
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.metadata import Metadata





T = TypeVar("T", bound="UpdateResidentialLineBody")



@_attrs_define
class UpdateResidentialLineBody:
    """ `plan` is required unless the request sends another of these fields.

        Attributes:
            plan (UpdateResidentialLineBodyPlan | Unset):
            name (None | str | Unset): The line's name. Null clears it, and the line then shows by its handle.
            number (str | Unset): One of your numbers, as E.164 digits, to be the line's number and its caller ID. Example:
                61755512345.
            safety_reason (bool | Unset): `true` changes the line's number for a safety reason, with no charge, and releases
                the number it had. Send `number` to use one of yours, or leave it out to have a new one ordered. Default: False.
            out_of_area_acknowledged (bool | Unset): `true` confirms that the customer has been given the out of area notice
                in writing and understands it. Needed with `number`, `safetyReason` or `endUser` when that gives the customer an
                Australian geographic number from another area than their address, or we could not place the address. Without it
                the change is a 422 on this field, with the notice in the message. Default: False.
            force_private_cli (bool | Unset): Present every outbound call as Private, whatever the phone sends.
            default_state (None | Unset | UpdateResidentialLineBodyDefaultStateType1 |
                UpdateResidentialLineBodyDefaultStateType2Type1 | UpdateResidentialLineBodyDefaultStateType3Type1): The line's
                default state, for 8-digit local dialling. Null clears it.
            recording_enabled (bool | Unset): `true` orders call recording, for a monthly charge, as on a trunk. `false`
                cancels it, and recordings already made are kept. Every call on the line is recorded, with no announcement. You
                are responsible for telling the people who use the line, and their callers, that calls may be recorded. Turning
                it on needs `acknowledgeRecording: true` and an account that may place orders.
            acknowledge_recording (bool | Unset): With `recordingEnabled: true` on a line without recording, this confirms
                that you accept the monthly recording charge and are responsible for telling the line's users and callers.
                Without it the request answers `422` `charge_acknowledgement_required`, with `error.consent` and `error.charge`.
                You do not need it to turn recording off. Default: False.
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
            end_user (None | str | Unset): The end user to give the line to, by its public number. Null takes the line back
                from its end user. Example: 100042.
     """

    plan: UpdateResidentialLineBodyPlan | Unset = UNSET
    name: None | str | Unset = UNSET
    number: str | Unset = UNSET
    safety_reason: bool | Unset = False
    out_of_area_acknowledged: bool | Unset = False
    force_private_cli: bool | Unset = UNSET
    default_state: None | Unset | UpdateResidentialLineBodyDefaultStateType1 | UpdateResidentialLineBodyDefaultStateType2Type1 | UpdateResidentialLineBodyDefaultStateType3Type1 = UNSET
    recording_enabled: bool | Unset = UNSET
    acknowledge_recording: bool | Unset = False
    external_ref: None | str | Unset = UNSET
    metadata: Metadata | None | Unset = UNSET
    end_user: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        plan: str | Unset = UNSET
        if not isinstance(self.plan, Unset):
            plan = self.plan


        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        number = self.number

        safety_reason = self.safety_reason

        out_of_area_acknowledged = self.out_of_area_acknowledged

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

        end_user: None | str | Unset
        if isinstance(self.end_user, Unset):
            end_user = UNSET
        else:
            end_user = self.end_user


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if plan is not UNSET:
            field_dict["plan"] = plan
        if name is not UNSET:
            field_dict["name"] = name
        if number is not UNSET:
            field_dict["number"] = number
        if safety_reason is not UNSET:
            field_dict["safetyReason"] = safety_reason
        if out_of_area_acknowledged is not UNSET:
            field_dict["outOfAreaAcknowledged"] = out_of_area_acknowledged
        if force_private_cli is not UNSET:
            field_dict["forcePrivateCli"] = force_private_cli
        if default_state is not UNSET:
            field_dict["defaultState"] = default_state
        if recording_enabled is not UNSET:
            field_dict["recordingEnabled"] = recording_enabled
        if acknowledge_recording is not UNSET:
            field_dict["acknowledgeRecording"] = acknowledge_recording
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if end_user is not UNSET:
            field_dict["endUser"] = end_user

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        _plan = d.pop("plan", UNSET)
        plan: UpdateResidentialLineBodyPlan | Unset
        if isinstance(_plan,  Unset):
            plan = UNSET
        else:
            plan = check_update_residential_line_body_plan(_plan)




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        number = d.pop("number", UNSET)

        safety_reason = d.pop("safetyReason", UNSET)

        out_of_area_acknowledged = d.pop("outOfAreaAcknowledged", UNSET)

        force_private_cli = d.pop("forcePrivateCli", UNSET)

        def _parse_default_state(data: object) -> None | Unset | UpdateResidentialLineBodyDefaultStateType1 | UpdateResidentialLineBodyDefaultStateType2Type1 | UpdateResidentialLineBodyDefaultStateType3Type1:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                default_state_type_1 = check_update_residential_line_body_default_state_type_1(data)



                return default_state_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                default_state_type_2_type_1 = check_update_residential_line_body_default_state_type_2_type_1(data)



                return default_state_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                default_state_type_3_type_1 = check_update_residential_line_body_default_state_type_3_type_1(data)



                return default_state_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateResidentialLineBodyDefaultStateType1 | UpdateResidentialLineBodyDefaultStateType2Type1 | UpdateResidentialLineBodyDefaultStateType3Type1, data)

        default_state = _parse_default_state(d.pop("defaultState", UNSET))


        recording_enabled = d.pop("recordingEnabled", UNSET)

        acknowledge_recording = d.pop("acknowledgeRecording", UNSET)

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


        def _parse_end_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user = _parse_end_user(d.pop("endUser", UNSET))


        update_residential_line_body = cls(
            plan=plan,
            name=name,
            number=number,
            safety_reason=safety_reason,
            out_of_area_acknowledged=out_of_area_acknowledged,
            force_private_cli=force_private_cli,
            default_state=default_state,
            recording_enabled=recording_enabled,
            acknowledge_recording=acknowledge_recording,
            external_ref=external_ref,
            metadata=metadata,
            end_user=end_user,
        )


        update_residential_line_body.additional_properties = d
        return update_residential_line_body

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
