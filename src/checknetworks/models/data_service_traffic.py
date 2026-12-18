from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_service_traffic_window import check_data_service_traffic_window
from ..models.data_service_traffic_window import DataServiceTrafficWindow
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.data_service_traffic_series_item import DataServiceTrafficSeriesItem





T = TypeVar("T", bound="DataServiceTraffic")



@_attrs_define
class DataServiceTraffic:
    """ A data service's traffic over a window, as the portal's Throughput chart draws it. A missing figure is null, never
    zero.

        Attributes:
            id (str): The product reference, an NBN PRI or an Opticomm product. Example: PRI000123456789.
            service_id (None | str): The service reference on the network, such as an NBN AVC. Example: AVC000248080281.
            window (DataServiceTrafficWindow):  Example: 24h.
            from_ (datetime.datetime):
            to (datetime.datetime):
            step_seconds (int): The time between points. 300 for 24 hours, 1800 for 7 days, 7200 for 30 days. Example: 300.
            online (bool | None): Whether the service's session is up now, or null when we have not heard.
            series (list[DataServiceTrafficSeriesItem]): One point a step, oldest first.
     """

    id: str
    service_id: None | str
    window: DataServiceTrafficWindow
    from_: datetime.datetime
    to: datetime.datetime
    step_seconds: int
    online: bool | None
    series: list[DataServiceTrafficSeriesItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.data_service_traffic_series_item import DataServiceTrafficSeriesItem # noqa: PLC0415
        id = self.id

        service_id: None | str
        service_id = self.service_id

        window: str = self.window

        from_ = self.from_.isoformat()

        to = self.to.isoformat()

        step_seconds = self.step_seconds

        online: bool | None
        online = self.online

        series = []
        for series_item_data in self.series:
            series_item = series_item_data.to_dict()
            series.append(series_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "serviceId": service_id,
            "window": window,
            "from": from_,
            "to": to,
            "stepSeconds": step_seconds,
            "online": online,
            "series": series,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_service_traffic_series_item import DataServiceTrafficSeriesItem # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        def _parse_service_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        service_id = _parse_service_id(d.pop("serviceId"))


        window = check_data_service_traffic_window(d.pop("window"))




        from_ = datetime.datetime.fromisoformat(d.pop("from"))




        to = datetime.datetime.fromisoformat(d.pop("to"))




        step_seconds = d.pop("stepSeconds")

        def _parse_online(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        online = _parse_online(d.pop("online"))


        series = []
        _series = d.pop("series")
        for series_item_data in (_series):
            series_item = DataServiceTrafficSeriesItem.from_dict(series_item_data)



            series.append(series_item)


        data_service_traffic = cls(
            id=id,
            service_id=service_id,
            window=window,
            from_=from_,
            to=to,
            step_seconds=step_seconds,
            online=online,
            series=series,
        )


        data_service_traffic.additional_properties = d
        return data_service_traffic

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
