from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_service_test_avc_body_resync_type import check_post_service_test_avc_body_resync_type
from ..models.post_service_test_avc_body_resync_type import PostServiceTestAvcBodyResyncType
from ..models.post_service_test_avc_body_technology import check_post_service_test_avc_body_technology
from ..models.post_service_test_avc_body_technology import PostServiceTestAvcBodyTechnology
from ..models.post_service_test_avc_body_test import check_post_service_test_avc_body_test
from ..models.post_service_test_avc_body_test import PostServiceTestAvcBodyTest
from ..models.post_service_test_avc_body_traffic_class import check_post_service_test_avc_body_traffic_class
from ..models.post_service_test_avc_body_traffic_class import PostServiceTestAvcBodyTrafficClass
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PostServiceTestAvcBody")



@_attrs_define
class PostServiceTestAvcBody:
    """ 
        Attributes:
            service_ref (str): Access Virtual Circuit (AVC) ID Reference.
                For Example: "AVC000000000000"
            test (PostServiceTestAvcBodyTest): The test to be run against this AVC service
            traffic_class (PostServiceTestAvcBodyTrafficClass | Unset): This field is for the "Network Performance Test"
                test only. It is mandatory for that test.
                The traffic class on which to perform the test:
                  - "TC-1" - Traffic Class #1
                  - "TC-2" - Traffic Class #2
            resync_type (PostServiceTestAvcBodyResyncType | Unset): This field is for the "Line Quality Diagnostic" test
                only. It is mandatory for that test.
                  - "No Resync" - the test will run without resynchronisation;
                  - "Normal" - the test will run with resynchronisation in Normal Initialisation mode, collecting the HLOG and
                QLN;
                  - "Robust" - the test will run with resynchronisation in Robust Initialisation mode, collecting the HLOG and
                QLN and provide a longer initialisation time with less strict parameters;
            monitoring_duration (int | Unset): (Optional) This field is for the "Line Quality Diagnostic" test only.
                The monitoring duration in minutes. If not provided, the test will run with the default duration of 6 minutes.
                 Default: 6.
            packet_size (int | Unset): (Optional) This field is for the "Loopback" test only.
                The packet size for performing a loopback test, if not provided the test will be run with a pre-configured
                default packet size.
                The minimum accepted value is 64 and the maximum accepted value is 1500.
            force_test (bool | Unset): This field is for the "Metallic Line Test" test only. It is mandatory if the AVC is
                on a NFAS (Fibre) line, but must not be specified if the AVC is on a NCAS (FTTB, FTTC, FTTN) line.
                Whether or not to force a test if there is a call in progress on the target line:
                  - "true" - the test will run even if there is a call in progress, resulting in the call being dropped.
                  - "false" - the test will not be progressed if there is a call in progress.
            technology (PostServiceTestAvcBodyTechnology | Unset): This field is for the "Metallic Line Test" test only.
                The test parameters differ based off the line technology. If this AVC is known to Check Networks the technology
                will be detected automatically, if the AVC is unknown to Check Networks you must specify the line technology
                here, otherwise the test request will be rejected.
            force_measurement (bool | Unset): This field is for the "Single End Line Test" test only. It is mandatory for
                that test.
                Forces the testing platform to provide detailed measurements on the associated Copper Loop.
     """

    service_ref: str
    test: PostServiceTestAvcBodyTest
    traffic_class: PostServiceTestAvcBodyTrafficClass | Unset = UNSET
    resync_type: PostServiceTestAvcBodyResyncType | Unset = UNSET
    monitoring_duration: int | Unset = 6
    packet_size: int | Unset = UNSET
    force_test: bool | Unset = UNSET
    technology: PostServiceTestAvcBodyTechnology | Unset = UNSET
    force_measurement: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        service_ref = self.service_ref

        test: str = self.test

        traffic_class: str | Unset = UNSET
        if not isinstance(self.traffic_class, Unset):
            traffic_class = self.traffic_class


        resync_type: str | Unset = UNSET
        if not isinstance(self.resync_type, Unset):
            resync_type = self.resync_type


        monitoring_duration = self.monitoring_duration

        packet_size = self.packet_size

        force_test = self.force_test

        technology: str | Unset = UNSET
        if not isinstance(self.technology, Unset):
            technology = self.technology


        force_measurement = self.force_measurement


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceRef": service_ref,
            "test": test,
        })
        if traffic_class is not UNSET:
            field_dict["trafficClass"] = traffic_class
        if resync_type is not UNSET:
            field_dict["resyncType"] = resync_type
        if monitoring_duration is not UNSET:
            field_dict["monitoringDuration"] = monitoring_duration
        if packet_size is not UNSET:
            field_dict["packetSize"] = packet_size
        if force_test is not UNSET:
            field_dict["forceTest"] = force_test
        if technology is not UNSET:
            field_dict["technology"] = technology
        if force_measurement is not UNSET:
            field_dict["forceMeasurement"] = force_measurement

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        service_ref = d.pop("serviceRef")

        test = check_post_service_test_avc_body_test(d.pop("test"))




        _traffic_class = d.pop("trafficClass", UNSET)
        traffic_class: PostServiceTestAvcBodyTrafficClass | Unset
        if isinstance(_traffic_class,  Unset):
            traffic_class = UNSET
        else:
            traffic_class = check_post_service_test_avc_body_traffic_class(_traffic_class)




        _resync_type = d.pop("resyncType", UNSET)
        resync_type: PostServiceTestAvcBodyResyncType | Unset
        if isinstance(_resync_type,  Unset):
            resync_type = UNSET
        else:
            resync_type = check_post_service_test_avc_body_resync_type(_resync_type)




        monitoring_duration = d.pop("monitoringDuration", UNSET)

        packet_size = d.pop("packetSize", UNSET)

        force_test = d.pop("forceTest", UNSET)

        _technology = d.pop("technology", UNSET)
        technology: PostServiceTestAvcBodyTechnology | Unset
        if isinstance(_technology,  Unset):
            technology = UNSET
        else:
            technology = check_post_service_test_avc_body_technology(_technology)




        force_measurement = d.pop("forceMeasurement", UNSET)

        post_service_test_avc_body = cls(
            service_ref=service_ref,
            test=test,
            traffic_class=traffic_class,
            resync_type=resync_type,
            monitoring_duration=monitoring_duration,
            packet_size=packet_size,
            force_test=force_test,
            technology=technology,
            force_measurement=force_measurement,
        )


        post_service_test_avc_body.additional_properties = d
        return post_service_test_avc_body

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
