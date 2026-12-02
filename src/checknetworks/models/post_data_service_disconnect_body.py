from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="PostDataServiceDisconnectBody")



@_attrs_define
class PostDataServiceDisconnectBody:
    """ 
        Attributes:
            cease_on (datetime.date | None | Unset): The day the service ceases, `YYYY-MM-DD`, from today to 90 days ahead.
                Today when absent. Example: 2026-12-01.
            acknowledge_early_termination (bool | Unset): Accept the early termination charge on a service still in
                contract. Default: False.
     """

    cease_on: datetime.date | None | Unset = UNSET
    acknowledge_early_termination: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        cease_on: None | str | Unset
        if isinstance(self.cease_on, Unset):
            cease_on = UNSET
        elif isinstance(self.cease_on, datetime.date):
            cease_on = self.cease_on.isoformat()
        else:
            cease_on = self.cease_on

        acknowledge_early_termination = self.acknowledge_early_termination


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if cease_on is not UNSET:
            field_dict["ceaseOn"] = cease_on
        if acknowledge_early_termination is not UNSET:
            field_dict["acknowledgeEarlyTermination"] = acknowledge_early_termination

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_cease_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cease_on_type_0 = datetime.date.fromisoformat(data)



                return cease_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        cease_on = _parse_cease_on(d.pop("ceaseOn", UNSET))


        acknowledge_early_termination = d.pop("acknowledgeEarlyTermination", UNSET)

        post_data_service_disconnect_body = cls(
            cease_on=cease_on,
            acknowledge_early_termination=acknowledge_early_termination,
        )


        post_data_service_disconnect_body.additional_properties = d
        return post_data_service_disconnect_body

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
