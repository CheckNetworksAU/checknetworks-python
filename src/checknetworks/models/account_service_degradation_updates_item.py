from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.account_service_degradation_updates_item_kind import AccountServiceDegradationUpdatesItemKind
from ..models.account_service_degradation_updates_item_kind import check_account_service_degradation_updates_item_kind
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.account_service_degradation_updates_item_pois_item import AccountServiceDegradationUpdatesItemPoisItem





T = TypeVar("T", bound="AccountServiceDegradationUpdatesItem")



@_attrs_define
class AccountServiceDegradationUpdatesItem:
    """ 
        Attributes:
            kind (AccountServiceDegradationUpdatesItemKind):
            title (str):
            impact (None | str): What we told customers they would experience. Example: Slower in the evening peak..
            expected_resolution_at (datetime.datetime | None): The date we expected it fixed by, in UTC, as at this notice.
            pois (list[AccountServiceDegradationUpdatesItemPoisItem]): The POIs it covered as at this notice.
            posted_at (datetime.datetime): When the notice was sent, in UTC.
     """

    kind: AccountServiceDegradationUpdatesItemKind
    title: str
    impact: None | str
    expected_resolution_at: datetime.datetime | None
    pois: list[AccountServiceDegradationUpdatesItemPoisItem]
    posted_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.account_service_degradation_updates_item_pois_item import AccountServiceDegradationUpdatesItemPoisItem # noqa: PLC0415
        kind: str = self.kind

        title = self.title

        impact: None | str
        impact = self.impact

        expected_resolution_at: None | str
        if isinstance(self.expected_resolution_at, datetime.datetime):
            expected_resolution_at = self.expected_resolution_at.isoformat()
        else:
            expected_resolution_at = self.expected_resolution_at

        pois = []
        for pois_item_data in self.pois:
            pois_item = pois_item_data.to_dict()
            pois.append(pois_item)



        posted_at = self.posted_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "kind": kind,
            "title": title,
            "impact": impact,
            "expectedResolutionAt": expected_resolution_at,
            "pois": pois,
            "postedAt": posted_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_service_degradation_updates_item_pois_item import AccountServiceDegradationUpdatesItemPoisItem # noqa: PLC0415
        d = dict(src_dict)
        kind = check_account_service_degradation_updates_item_kind(d.pop("kind"))




        title = d.pop("title")

        def _parse_impact(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        impact = _parse_impact(d.pop("impact"))


        def _parse_expected_resolution_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expected_resolution_at_type_0 = datetime.datetime.fromisoformat(data)



                return expected_resolution_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        expected_resolution_at = _parse_expected_resolution_at(d.pop("expectedResolutionAt"))


        pois = []
        _pois = d.pop("pois")
        for pois_item_data in (_pois):
            pois_item = AccountServiceDegradationUpdatesItemPoisItem.from_dict(pois_item_data)



            pois.append(pois_item)


        posted_at = datetime.datetime.fromisoformat(d.pop("postedAt"))




        account_service_degradation_updates_item = cls(
            kind=kind,
            title=title,
            impact=impact,
            expected_resolution_at=expected_resolution_at,
            pois=pois,
            posted_at=posted_at,
        )


        account_service_degradation_updates_item.additional_properties = d
        return account_service_degradation_updates_item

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
