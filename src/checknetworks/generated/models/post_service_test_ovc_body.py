from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_service_test_ovc_body_class_of_service import check_post_service_test_ovc_body_class_of_service
from ..models.post_service_test_ovc_body_class_of_service import PostServiceTestOvcBodyClassOfService
from ..models.post_service_test_ovc_body_test import check_post_service_test_ovc_body_test
from ..models.post_service_test_ovc_body_test import PostServiceTestOvcBodyTest
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="PostServiceTestOvcBody")



@_attrs_define
class PostServiceTestOvcBody:
    """ 
        Attributes:
            service_ref (str): The OVC reference number that identifies the service to run the test against.
                For example, "OVC000000000000"
            test (PostServiceTestOvcBodyTest): The test to be run against this EE service (OVC)
            packet_size (int | Unset): (Optional) This field is for the "EE Loopback" test only.
                The packet size for performing a loopback test, if not provided the test will be run with a pre-configured
                default packet size.
                The minimum accepted value is 64 and the maximum accepted value is 1500.
            class_of_service (PostServiceTestOvcBodyClassOfService | Unset): This field is for the "EE NPT Statistical" test
                only. It is mandatory for that test.
                Class of Service (CoS) indicator for the EE Service
            start_date_time (datetime.datetime | Unset): This field is for the "EE NPT Statistical" test only. It is
                mandatory for that test.
                Start Time of the NPT test
            end_date_time (datetime.datetime | Unset): This field is for the "EE NPT Statistical" test only. It is mandatory
                for that test.
                End Time of the NPT test
            ee_cos_low (bool | Unset): This field is for the "EE Loopback" test only. At least one of the "eeCosLow",
                "eeCosMedium" or "eeCosHigh" fields must be true for the test.
                Include the "LOW" Class of Service in the EE Loopback test.
            ee_cos_medium (bool | Unset): This field is for the "EE Loopback" test only. At least one of the "eeCosLow",
                "eeCosMedium" or "eeCosHigh" fields must be true for the test.
                Include the "MEDIUM" Class of Service in the EE Loopback test.
            ee_cos_high (bool | Unset): This field is for the "EE Loopback" test only. At least one of the "eeCosLow",
                "eeCosMedium" or "eeCosHigh" fields must be true for the test.
                Include the "HIGH" Class of Service in the EE Loopback test.
     """

    service_ref: str
    test: PostServiceTestOvcBodyTest
    packet_size: int | Unset = UNSET
    class_of_service: PostServiceTestOvcBodyClassOfService | Unset = UNSET
    start_date_time: datetime.datetime | Unset = UNSET
    end_date_time: datetime.datetime | Unset = UNSET
    ee_cos_low: bool | Unset = UNSET
    ee_cos_medium: bool | Unset = UNSET
    ee_cos_high: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        service_ref = self.service_ref

        test: str = self.test

        packet_size = self.packet_size

        class_of_service: str | Unset = UNSET
        if not isinstance(self.class_of_service, Unset):
            class_of_service = self.class_of_service


        start_date_time: str | Unset = UNSET
        if not isinstance(self.start_date_time, Unset):
            start_date_time = self.start_date_time.isoformat()

        end_date_time: str | Unset = UNSET
        if not isinstance(self.end_date_time, Unset):
            end_date_time = self.end_date_time.isoformat()

        ee_cos_low = self.ee_cos_low

        ee_cos_medium = self.ee_cos_medium

        ee_cos_high = self.ee_cos_high


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceRef": service_ref,
            "test": test,
        })
        if packet_size is not UNSET:
            field_dict["packetSize"] = packet_size
        if class_of_service is not UNSET:
            field_dict["classOfService"] = class_of_service
        if start_date_time is not UNSET:
            field_dict["startDateTime"] = start_date_time
        if end_date_time is not UNSET:
            field_dict["endDateTime"] = end_date_time
        if ee_cos_low is not UNSET:
            field_dict["eeCosLow"] = ee_cos_low
        if ee_cos_medium is not UNSET:
            field_dict["eeCosMedium"] = ee_cos_medium
        if ee_cos_high is not UNSET:
            field_dict["eeCosHigh"] = ee_cos_high

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        service_ref = d.pop("serviceRef")

        test = check_post_service_test_ovc_body_test(d.pop("test"))




        packet_size = d.pop("packetSize", UNSET)

        _class_of_service = d.pop("classOfService", UNSET)
        class_of_service: PostServiceTestOvcBodyClassOfService | Unset
        if isinstance(_class_of_service,  Unset):
            class_of_service = UNSET
        else:
            class_of_service = check_post_service_test_ovc_body_class_of_service(_class_of_service)




        _start_date_time = d.pop("startDateTime", UNSET)
        start_date_time: datetime.datetime | Unset
        if isinstance(_start_date_time,  Unset):
            start_date_time = UNSET
        else:
            start_date_time = datetime.datetime.fromisoformat(_start_date_time)




        _end_date_time = d.pop("endDateTime", UNSET)
        end_date_time: datetime.datetime | Unset
        if isinstance(_end_date_time,  Unset):
            end_date_time = UNSET
        else:
            end_date_time = datetime.datetime.fromisoformat(_end_date_time)




        ee_cos_low = d.pop("eeCosLow", UNSET)

        ee_cos_medium = d.pop("eeCosMedium", UNSET)

        ee_cos_high = d.pop("eeCosHigh", UNSET)

        post_service_test_ovc_body = cls(
            service_ref=service_ref,
            test=test,
            packet_size=packet_size,
            class_of_service=class_of_service,
            start_date_time=start_date_time,
            end_date_time=end_date_time,
            ee_cos_low=ee_cos_low,
            ee_cos_medium=ee_cos_medium,
            ee_cos_high=ee_cos_high,
        )


        post_service_test_ovc_body.additional_properties = d
        return post_service_test_ovc_body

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
