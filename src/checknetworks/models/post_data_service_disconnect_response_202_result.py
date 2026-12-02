from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_data_service_disconnect_response_202_result_status import check_post_data_service_disconnect_response_202_result_status
from ..models.post_data_service_disconnect_response_202_result_status import PostDataServiceDisconnectResponse202ResultStatus
from ..models.post_data_service_disconnect_response_202_result_type import check_post_data_service_disconnect_response_202_result_type
from ..models.post_data_service_disconnect_response_202_result_type import PostDataServiceDisconnectResponse202ResultType
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.booked_change_ref_type_0 import BookedChangeRefType0





T = TypeVar("T", bound="PostDataServiceDisconnectResponse202Result")



@_attrs_define
class PostDataServiceDisconnectResponse202Result:
    """ 
        Attributes:
            order_id (None | str): The cease order's id, on GET /data/orders/{id}. Null for a booked disconnect.
            href (None | str): Link to the order on the Check Networks API.
            type_ (PostDataServiceDisconnectResponse202ResultType):
            status (PostDataServiceDisconnectResponse202ResultStatus): `InProgress` when the carrier has the cease now.
                `Scheduled` when it is booked for `ceaseOn`.
            service (str): The service's product reference.
            cease_on (datetime.date):
            booked_change (BookedChangeRefType0 | None): The change booked on this service or trunk for a later date, or
                null when there is none. `GET /account/booked-changes` lists it in full. `DELETE /account/booked-changes/{id}`
                cancels it.
     """

    order_id: None | str
    href: None | str
    type_: PostDataServiceDisconnectResponse202ResultType
    status: PostDataServiceDisconnectResponse202ResultStatus
    service: str
    cease_on: datetime.date
    booked_change: BookedChangeRefType0 | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.booked_change_ref_type_0 import BookedChangeRefType0 # noqa: PLC0415
        order_id: None | str
        order_id = self.order_id

        href: None | str
        href = self.href

        type_: str = self.type_

        status: str = self.status

        service = self.service

        cease_on = self.cease_on.isoformat()

        booked_change: dict[str, Any] | None
        if isinstance(self.booked_change, BookedChangeRefType0):
            booked_change = self.booked_change.to_dict()
        else:
            booked_change = self.booked_change


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "orderId": order_id,
            "href": href,
            "type": type_,
            "status": status,
            "service": service,
            "ceaseOn": cease_on,
            "bookedChange": booked_change,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.booked_change_ref_type_0 import BookedChangeRefType0 # noqa: PLC0415
        d = dict(src_dict)
        def _parse_order_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        order_id = _parse_order_id(d.pop("orderId"))


        def _parse_href(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        href = _parse_href(d.pop("href"))


        type_ = check_post_data_service_disconnect_response_202_result_type(d.pop("type"))




        status = check_post_data_service_disconnect_response_202_result_status(d.pop("status"))




        service = d.pop("service")

        cease_on = datetime.date.fromisoformat(d.pop("ceaseOn"))




        def _parse_booked_change(data: object) -> BookedChangeRefType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_booked_change_ref_type_0 = BookedChangeRefType0.from_dict(data)



                return componentsschemas_booked_change_ref_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BookedChangeRefType0 | None, data)

        booked_change = _parse_booked_change(d.pop("bookedChange"))


        post_data_service_disconnect_response_202_result = cls(
            order_id=order_id,
            href=href,
            type_=type_,
            status=status,
            service=service,
            cease_on=cease_on,
            booked_change=booked_change,
        )


        post_data_service_disconnect_response_202_result.additional_properties = d
        return post_data_service_disconnect_response_202_result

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
