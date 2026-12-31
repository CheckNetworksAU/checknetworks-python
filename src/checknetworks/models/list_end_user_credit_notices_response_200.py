from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.end_user_credit_notice import EndUserCreditNotice
  from ..models.list_end_user_credit_notices_response_200_on_hold_item import ListEndUserCreditNoticesResponse200OnHoldItem





T = TypeVar("T", bound="ListEndUserCreditNoticesResponse200")



@_attrs_define
class ListEndUserCreditNoticesResponse200:
    """ 
        Attributes:
            results (list[EndUserCreditNotice]):
            suspension_allowed_from (datetime.date | None): The first day you may suspend them for non-payment. Null
                when no notice covers what is overdue now.
            disconnection_allowed_from (datetime.date | None): The first day you may end a service for non-payment. Null
                when no notice covers what is overdue now.
            on_hold (list[ListEndUserCreditNoticesResponse200OnHoldItem]): Amounts on hold for a dispute or a complaint.
                Don't chase
                these or act on them; anything else overdue isn't held.
     """

    results: list[EndUserCreditNotice]
    suspension_allowed_from: datetime.date | None
    disconnection_allowed_from: datetime.date | None
    on_hold: list[ListEndUserCreditNoticesResponse200OnHoldItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.end_user_credit_notice import EndUserCreditNotice # noqa: PLC0415
        from ..models.list_end_user_credit_notices_response_200_on_hold_item import ListEndUserCreditNoticesResponse200OnHoldItem # noqa: PLC0415
        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)



        suspension_allowed_from: None | str
        if isinstance(self.suspension_allowed_from, datetime.date):
            suspension_allowed_from = self.suspension_allowed_from.isoformat()
        else:
            suspension_allowed_from = self.suspension_allowed_from

        disconnection_allowed_from: None | str
        if isinstance(self.disconnection_allowed_from, datetime.date):
            disconnection_allowed_from = self.disconnection_allowed_from.isoformat()
        else:
            disconnection_allowed_from = self.disconnection_allowed_from

        on_hold = []
        for on_hold_item_data in self.on_hold:
            on_hold_item = on_hold_item_data.to_dict()
            on_hold.append(on_hold_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "results": results,
            "suspensionAllowedFrom": suspension_allowed_from,
            "disconnectionAllowedFrom": disconnection_allowed_from,
            "onHold": on_hold,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.end_user_credit_notice import EndUserCreditNotice # noqa: PLC0415
        from ..models.list_end_user_credit_notices_response_200_on_hold_item import ListEndUserCreditNoticesResponse200OnHoldItem # noqa: PLC0415
        d = dict(src_dict)
        results = []
        _results = d.pop("results")
        for results_item_data in (_results):
            results_item = EndUserCreditNotice.from_dict(results_item_data)



            results.append(results_item)


        def _parse_suspension_allowed_from(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                suspension_allowed_from_type_0 = datetime.date.fromisoformat(data)



                return suspension_allowed_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        suspension_allowed_from = _parse_suspension_allowed_from(d.pop("suspensionAllowedFrom"))


        def _parse_disconnection_allowed_from(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                disconnection_allowed_from_type_0 = datetime.date.fromisoformat(data)



                return disconnection_allowed_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        disconnection_allowed_from = _parse_disconnection_allowed_from(d.pop("disconnectionAllowedFrom"))


        on_hold = []
        _on_hold = d.pop("onHold")
        for on_hold_item_data in (_on_hold):
            on_hold_item = ListEndUserCreditNoticesResponse200OnHoldItem.from_dict(on_hold_item_data)



            on_hold.append(on_hold_item)


        list_end_user_credit_notices_response_200 = cls(
            results=results,
            suspension_allowed_from=suspension_allowed_from,
            disconnection_allowed_from=disconnection_allowed_from,
            on_hold=on_hold,
        )


        list_end_user_credit_notices_response_200.additional_properties = d
        return list_end_user_credit_notices_response_200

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
