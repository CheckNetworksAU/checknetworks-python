from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_delayed_order_response_200_result_status import check_get_delayed_order_response_200_result_status
from ..models.get_delayed_order_response_200_result_status import GetDelayedOrderResponse200ResultStatus
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="GetDelayedOrderResponse200Result")



@_attrs_define
class GetDelayedOrderResponse200Result:
    """ 
        Attributes:
            id (str | Unset): The Check Networks Delayed Order Reference.
            status (GetDelayedOrderResponse200ResultStatus | Unset):
            submit_date_time (datetime.datetime | None | Unset): When the order is scheduled to submit.
            loc_id (str | Unset):
            bandwidth_product_sku (str | Unset):
            restoration_sla_sku (None | str | Unset):
            customer_reference (str | Unset):
            ntd_id (None | str | Unset):
            unid_port_id (None | str | Unset):
     """

    id: str | Unset = UNSET
    status: GetDelayedOrderResponse200ResultStatus | Unset = UNSET
    submit_date_time: datetime.datetime | None | Unset = UNSET
    loc_id: str | Unset = UNSET
    bandwidth_product_sku: str | Unset = UNSET
    restoration_sla_sku: None | str | Unset = UNSET
    customer_reference: str | Unset = UNSET
    ntd_id: None | str | Unset = UNSET
    unid_port_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        submit_date_time: None | str | Unset
        if isinstance(self.submit_date_time, Unset):
            submit_date_time = UNSET
        elif isinstance(self.submit_date_time, datetime.datetime):
            submit_date_time = self.submit_date_time.isoformat()
        else:
            submit_date_time = self.submit_date_time

        loc_id = self.loc_id

        bandwidth_product_sku = self.bandwidth_product_sku

        restoration_sla_sku: None | str | Unset
        if isinstance(self.restoration_sla_sku, Unset):
            restoration_sla_sku = UNSET
        else:
            restoration_sla_sku = self.restoration_sla_sku

        customer_reference = self.customer_reference

        ntd_id: None | str | Unset
        if isinstance(self.ntd_id, Unset):
            ntd_id = UNSET
        else:
            ntd_id = self.ntd_id

        unid_port_id: None | str | Unset
        if isinstance(self.unid_port_id, Unset):
            unid_port_id = UNSET
        else:
            unid_port_id = self.unid_port_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if status is not UNSET:
            field_dict["status"] = status
        if submit_date_time is not UNSET:
            field_dict["submitDateTime"] = submit_date_time
        if loc_id is not UNSET:
            field_dict["locId"] = loc_id
        if bandwidth_product_sku is not UNSET:
            field_dict["bandwidthProductSku"] = bandwidth_product_sku
        if restoration_sla_sku is not UNSET:
            field_dict["restorationSlaSku"] = restoration_sla_sku
        if customer_reference is not UNSET:
            field_dict["customerReference"] = customer_reference
        if ntd_id is not UNSET:
            field_dict["ntdId"] = ntd_id
        if unid_port_id is not UNSET:
            field_dict["unidPortId"] = unid_port_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _status = d.pop("status", UNSET)
        status: GetDelayedOrderResponse200ResultStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_get_delayed_order_response_200_result_status(_status)




        def _parse_submit_date_time(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                submit_date_time_type_0 = datetime.datetime.fromisoformat(data)



                return submit_date_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        submit_date_time = _parse_submit_date_time(d.pop("submitDateTime", UNSET))


        loc_id = d.pop("locId", UNSET)

        bandwidth_product_sku = d.pop("bandwidthProductSku", UNSET)

        def _parse_restoration_sla_sku(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        restoration_sla_sku = _parse_restoration_sla_sku(d.pop("restorationSlaSku", UNSET))


        customer_reference = d.pop("customerReference", UNSET)

        def _parse_ntd_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ntd_id = _parse_ntd_id(d.pop("ntdId", UNSET))


        def _parse_unid_port_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unid_port_id = _parse_unid_port_id(d.pop("unidPortId", UNSET))


        get_delayed_order_response_200_result = cls(
            id=id,
            status=status,
            submit_date_time=submit_date_time,
            loc_id=loc_id,
            bandwidth_product_sku=bandwidth_product_sku,
            restoration_sla_sku=restoration_sla_sku,
            customer_reference=customer_reference,
            ntd_id=ntd_id,
            unid_port_id=unid_port_id,
        )


        get_delayed_order_response_200_result.additional_properties = d
        return get_delayed_order_response_200_result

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
