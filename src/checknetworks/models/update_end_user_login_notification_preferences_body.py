from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.update_end_user_login_notification_preferences_body_preferences_item import UpdateEndUserLoginNotificationPreferencesBodyPreferencesItem





T = TypeVar("T", bound="UpdateEndUserLoginNotificationPreferencesBody")



@_attrs_define
class UpdateEndUserLoginNotificationPreferencesBody:
    """ 
        Attributes:
            preferences (list[UpdateEndUserLoginNotificationPreferencesBodyPreferencesItem]):
     """

    preferences: list[UpdateEndUserLoginNotificationPreferencesBodyPreferencesItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_end_user_login_notification_preferences_body_preferences_item import UpdateEndUserLoginNotificationPreferencesBodyPreferencesItem # noqa: PLC0415
        preferences = []
        for preferences_item_data in self.preferences:
            preferences_item = preferences_item_data.to_dict()
            preferences.append(preferences_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "preferences": preferences,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_end_user_login_notification_preferences_body_preferences_item import UpdateEndUserLoginNotificationPreferencesBodyPreferencesItem # noqa: PLC0415
        d = dict(src_dict)
        preferences = []
        _preferences = d.pop("preferences")
        for preferences_item_data in (_preferences):
            preferences_item = UpdateEndUserLoginNotificationPreferencesBodyPreferencesItem.from_dict(preferences_item_data)



            preferences.append(preferences_item)


        update_end_user_login_notification_preferences_body = cls(
            preferences=preferences,
        )


        update_end_user_login_notification_preferences_body.additional_properties = d
        return update_end_user_login_notification_preferences_body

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
