from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.notification_settings_connection_problem_alerts import NotificationSettingsConnectionProblemAlerts
  from ..models.offline_alert_settings import OfflineAlertSettings





T = TypeVar("T", bound="NotificationSettings")



@_attrs_define
class NotificationSettings:
    """ Where automated mail goes, the account's service offline alerts, and the threshold for connection problem alerts.

        Attributes:
            notification_email (None | str): The address automated mail goes to, such as a NOC alias. Null sends it to your
                primary or billing contact (`fallbackEmail`). Example: noc@example.com.au.
            fallback_email (None | str): Where mail goes while `notificationEmail` is null. Example:
                accounts@example.com.au.
            offline_alerts (OfflineAlertSettings): Service offline alerts: the `service.offline` webhook when one of your
                live data services has been offline for 10 minutes, and `service.online` when it is back. Off until you turn
                them on. Services authenticated by the carrier's RADIUS, not ours, are not covered: we hold no session for them.
                The daily Connection Problems email is separate and still comes to the users who turned it on.
            connection_problem_alerts (NotificationSettingsConnectionProblemAlerts): The daily connection problem alert
                lists every live data service that dropped at least this many times in 24 hours. Each user turns the alert on in
                their own notification preferences in the portal.
     """

    notification_email: None | str
    fallback_email: None | str
    offline_alerts: OfflineAlertSettings
    connection_problem_alerts: NotificationSettingsConnectionProblemAlerts
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.notification_settings_connection_problem_alerts import NotificationSettingsConnectionProblemAlerts # noqa: PLC0415
        from ..models.offline_alert_settings import OfflineAlertSettings # noqa: PLC0415
        notification_email: None | str
        notification_email = self.notification_email

        fallback_email: None | str
        fallback_email = self.fallback_email

        offline_alerts = self.offline_alerts.to_dict()

        connection_problem_alerts = self.connection_problem_alerts.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "notificationEmail": notification_email,
            "fallbackEmail": fallback_email,
            "offlineAlerts": offline_alerts,
            "connectionProblemAlerts": connection_problem_alerts,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.notification_settings_connection_problem_alerts import NotificationSettingsConnectionProblemAlerts # noqa: PLC0415
        from ..models.offline_alert_settings import OfflineAlertSettings # noqa: PLC0415
        d = dict(src_dict)
        def _parse_notification_email(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        notification_email = _parse_notification_email(d.pop("notificationEmail"))


        def _parse_fallback_email(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        fallback_email = _parse_fallback_email(d.pop("fallbackEmail"))


        offline_alerts = OfflineAlertSettings.from_dict(d.pop("offlineAlerts"))




        connection_problem_alerts = NotificationSettingsConnectionProblemAlerts.from_dict(d.pop("connectionProblemAlerts"))




        notification_settings = cls(
            notification_email=notification_email,
            fallback_email=fallback_email,
            offline_alerts=offline_alerts,
            connection_problem_alerts=connection_problem_alerts,
        )


        notification_settings.additional_properties = d
        return notification_settings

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
