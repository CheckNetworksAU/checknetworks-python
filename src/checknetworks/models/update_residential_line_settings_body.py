from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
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
     """

    forwarding: UpdateResidentialLineSettingsBodyForwarding | Unset = UNSET
    do_not_disturb: bool | Unset = UNSET
    anonymous_reject: bool | Unset = UNSET
    call_waiting: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_residential_line_settings_body_forwarding import UpdateResidentialLineSettingsBodyForwarding # noqa: PLC0415
        forwarding: dict[str, Any] | Unset = UNSET
        if not isinstance(self.forwarding, Unset):
            forwarding = self.forwarding.to_dict()

        do_not_disturb = self.do_not_disturb

        anonymous_reject = self.anonymous_reject

        call_waiting = self.call_waiting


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

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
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

        update_residential_line_settings_body = cls(
            forwarding=forwarding,
            do_not_disturb=do_not_disturb,
            anonymous_reject=anonymous_reject,
            call_waiting=call_waiting,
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
