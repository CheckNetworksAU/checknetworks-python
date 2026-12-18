from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="PatchAccountNotificationSettingsBodyConnectionProblemAlerts")



@_attrs_define
class PatchAccountNotificationSettingsBodyConnectionProblemAlerts:
    """ 
        Attributes:
            min_dropouts (int | None): Dropouts in 24 hours at which a service is on the alert; null for the default, 10.
     """

    min_dropouts: int | None





    def to_dict(self) -> dict[str, Any]:
        min_dropouts: int | None
        min_dropouts = self.min_dropouts


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "minDropouts": min_dropouts,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_min_dropouts(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        min_dropouts = _parse_min_dropouts(d.pop("minDropouts"))


        patch_account_notification_settings_body_connection_problem_alerts = cls(
            min_dropouts=min_dropouts,
        )

        return patch_account_notification_settings_body_connection_problem_alerts

