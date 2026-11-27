from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.residential_line_settings_forwarding import ResidentialLineSettingsForwarding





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
            calling_permissions (list[str] | Unset): The kinds of number the line may call. It is shown for reference. We
                set it, and you cannot change it here.
     """

    forwarding: ResidentialLineSettingsForwarding | Unset = UNSET
    do_not_disturb: bool | Unset = UNSET
    anonymous_reject: bool | Unset = UNSET
    call_waiting: bool | Unset = UNSET
    calling_permissions: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.residential_line_settings_forwarding import ResidentialLineSettingsForwarding # noqa: PLC0415
        forwarding: dict[str, Any] | Unset = UNSET
        if not isinstance(self.forwarding, Unset):
            forwarding = self.forwarding.to_dict()

        do_not_disturb = self.do_not_disturb

        anonymous_reject = self.anonymous_reject

        call_waiting = self.call_waiting

        calling_permissions: list[str] | Unset = UNSET
        if not isinstance(self.calling_permissions, Unset):
            calling_permissions = self.calling_permissions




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
        if calling_permissions is not UNSET:
            field_dict["callingPermissions"] = calling_permissions

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.residential_line_settings_forwarding import ResidentialLineSettingsForwarding # noqa: PLC0415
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

        calling_permissions = cast(list[str], d.pop("callingPermissions", UNSET))


        residential_line_settings = cls(
            forwarding=forwarding,
            do_not_disturb=do_not_disturb,
            anonymous_reject=anonymous_reject,
            call_waiting=call_waiting,
            calling_permissions=calling_permissions,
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
