from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.patch_account_notification_settings_body_connection_problem_alerts import PatchAccountNotificationSettingsBodyConnectionProblemAlerts
  from ..models.patch_account_notification_settings_body_offline_alerts import PatchAccountNotificationSettingsBodyOfflineAlerts





T = TypeVar("T", bound="PatchAccountNotificationSettingsBody")



@_attrs_define
class PatchAccountNotificationSettingsBody:
    """ 
        Attributes:
            notification_email (None | str | Unset):
            offline_alerts (PatchAccountNotificationSettingsBodyOfflineAlerts | Unset):
            connection_problem_alerts (PatchAccountNotificationSettingsBodyConnectionProblemAlerts | Unset):
     """

    notification_email: None | str | Unset = UNSET
    offline_alerts: PatchAccountNotificationSettingsBodyOfflineAlerts | Unset = UNSET
    connection_problem_alerts: PatchAccountNotificationSettingsBodyConnectionProblemAlerts | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.patch_account_notification_settings_body_connection_problem_alerts import PatchAccountNotificationSettingsBodyConnectionProblemAlerts # noqa: PLC0415
        from ..models.patch_account_notification_settings_body_offline_alerts import PatchAccountNotificationSettingsBodyOfflineAlerts # noqa: PLC0415
        notification_email: None | str | Unset
        if isinstance(self.notification_email, Unset):
            notification_email = UNSET
        else:
            notification_email = self.notification_email

        offline_alerts: dict[str, Any] | Unset = UNSET
        if not isinstance(self.offline_alerts, Unset):
            offline_alerts = self.offline_alerts.to_dict()

        connection_problem_alerts: dict[str, Any] | Unset = UNSET
        if not isinstance(self.connection_problem_alerts, Unset):
            connection_problem_alerts = self.connection_problem_alerts.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if notification_email is not UNSET:
            field_dict["notificationEmail"] = notification_email
        if offline_alerts is not UNSET:
            field_dict["offlineAlerts"] = offline_alerts
        if connection_problem_alerts is not UNSET:
            field_dict["connectionProblemAlerts"] = connection_problem_alerts

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.patch_account_notification_settings_body_connection_problem_alerts import PatchAccountNotificationSettingsBodyConnectionProblemAlerts # noqa: PLC0415
        from ..models.patch_account_notification_settings_body_offline_alerts import PatchAccountNotificationSettingsBodyOfflineAlerts # noqa: PLC0415
        d = dict(src_dict)
        def _parse_notification_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notification_email = _parse_notification_email(d.pop("notificationEmail", UNSET))


        _offline_alerts = d.pop("offlineAlerts", UNSET)
        offline_alerts: PatchAccountNotificationSettingsBodyOfflineAlerts | Unset
        if isinstance(_offline_alerts,  Unset):
            offline_alerts = UNSET
        else:
            offline_alerts = PatchAccountNotificationSettingsBodyOfflineAlerts.from_dict(_offline_alerts)




        _connection_problem_alerts = d.pop("connectionProblemAlerts", UNSET)
        connection_problem_alerts: PatchAccountNotificationSettingsBodyConnectionProblemAlerts | Unset
        if isinstance(_connection_problem_alerts,  Unset):
            connection_problem_alerts = UNSET
        else:
            connection_problem_alerts = PatchAccountNotificationSettingsBodyConnectionProblemAlerts.from_dict(_connection_problem_alerts)




        patch_account_notification_settings_body = cls(
            notification_email=notification_email,
            offline_alerts=offline_alerts,
            connection_problem_alerts=connection_problem_alerts,
        )


        patch_account_notification_settings_body.additional_properties = d
        return patch_account_notification_settings_body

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
