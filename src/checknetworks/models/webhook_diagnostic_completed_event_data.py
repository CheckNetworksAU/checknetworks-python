from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_diagnostic_completed_event_data_network import check_webhook_diagnostic_completed_event_data_network
from ..models.webhook_diagnostic_completed_event_data_network import WebhookDiagnosticCompletedEventDataNetwork
from ..models.webhook_diagnostic_completed_event_data_result_type_1 import check_webhook_diagnostic_completed_event_data_result_type_1
from ..models.webhook_diagnostic_completed_event_data_result_type_1 import WebhookDiagnosticCompletedEventDataResultType1
from ..models.webhook_diagnostic_completed_event_data_result_type_2_type_1 import check_webhook_diagnostic_completed_event_data_result_type_2_type_1
from ..models.webhook_diagnostic_completed_event_data_result_type_2_type_1 import WebhookDiagnosticCompletedEventDataResultType2Type1
from ..models.webhook_diagnostic_completed_event_data_result_type_3_type_1 import check_webhook_diagnostic_completed_event_data_result_type_3_type_1
from ..models.webhook_diagnostic_completed_event_data_result_type_3_type_1 import WebhookDiagnosticCompletedEventDataResultType3Type1
from ..models.webhook_diagnostic_completed_event_data_service_type import check_webhook_diagnostic_completed_event_data_service_type
from ..models.webhook_diagnostic_completed_event_data_service_type import WebhookDiagnosticCompletedEventDataServiceType
from ..models.webhook_diagnostic_completed_event_data_status import check_webhook_diagnostic_completed_event_data_status
from ..models.webhook_diagnostic_completed_event_data_status import WebhookDiagnosticCompletedEventDataStatus
from typing import cast
import datetime






T = TypeVar("T", bound="WebhookDiagnosticCompletedEventData")



@_attrs_define
class WebhookDiagnosticCompletedEventData:
    """ 
        Attributes:
            test_id (str): The test's reference, as the diagnostics reads take it (`GET /nbn/diagnostics/{testRef}` or `GET
                /opticomm/diagnostics/{testRef}`). Example: WRI000000123456.
            service_type (WebhookDiagnosticCompletedEventDataServiceType):
            service_id (None | str): The service id used by the data endpoints. Example: AVC000123456789.
            network (WebhookDiagnosticCompletedEventDataNetwork): Which network's diagnostics endpoints read the test.
            test_type (str): The test, by the name the diagnostics reads give it. Example: NTD Status.
            status (WebhookDiagnosticCompletedEventDataStatus): How the test ended.
            result (None | WebhookDiagnosticCompletedEventDataResultType1 |
                WebhookDiagnosticCompletedEventDataResultType2Type1 | WebhookDiagnosticCompletedEventDataResultType3Type1):
                Whether the test passed. Null when there is no pass or fail, which means a cancelled or rejected test, an
                inconclusive one, or one whose result never arrived. When we cannot read the carrier's result at once, the event
                waits for it, for up to 7 days. Read the test for its measurements.
            reason (None | str): The carrier's note on the outcome, when it gave one. Example: Success.
            completed_at (datetime.datetime): When the test finished.
     """

    test_id: str
    service_type: WebhookDiagnosticCompletedEventDataServiceType
    service_id: None | str
    network: WebhookDiagnosticCompletedEventDataNetwork
    test_type: str
    status: WebhookDiagnosticCompletedEventDataStatus
    result: None | WebhookDiagnosticCompletedEventDataResultType1 | WebhookDiagnosticCompletedEventDataResultType2Type1 | WebhookDiagnosticCompletedEventDataResultType3Type1
    reason: None | str
    completed_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        test_id = self.test_id

        service_type: str = self.service_type

        service_id: None | str
        service_id = self.service_id

        network: str = self.network

        test_type = self.test_type

        status: str = self.status

        result: None | str
        if isinstance(self.result, str):
            result = self.result
        elif isinstance(self.result, str):
            result = self.result
        elif isinstance(self.result, str):
            result = self.result
        else:
            result = self.result

        reason: None | str
        reason = self.reason

        completed_at = self.completed_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "testId": test_id,
            "serviceType": service_type,
            "serviceId": service_id,
            "network": network,
            "testType": test_type,
            "status": status,
            "result": result,
            "reason": reason,
            "completedAt": completed_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        test_id = d.pop("testId")

        service_type = check_webhook_diagnostic_completed_event_data_service_type(d.pop("serviceType"))




        def _parse_service_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        service_id = _parse_service_id(d.pop("serviceId"))


        network = check_webhook_diagnostic_completed_event_data_network(d.pop("network"))




        test_type = d.pop("testType")

        status = check_webhook_diagnostic_completed_event_data_status(d.pop("status"))




        def _parse_result(data: object) -> None | WebhookDiagnosticCompletedEventDataResultType1 | WebhookDiagnosticCompletedEventDataResultType2Type1 | WebhookDiagnosticCompletedEventDataResultType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                result_type_1 = check_webhook_diagnostic_completed_event_data_result_type_1(data)



                return result_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                result_type_2_type_1 = check_webhook_diagnostic_completed_event_data_result_type_2_type_1(data)



                return result_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                result_type_3_type_1 = check_webhook_diagnostic_completed_event_data_result_type_3_type_1(data)



                return result_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | WebhookDiagnosticCompletedEventDataResultType1 | WebhookDiagnosticCompletedEventDataResultType2Type1 | WebhookDiagnosticCompletedEventDataResultType3Type1, data)

        result = _parse_result(d.pop("result"))


        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))


        completed_at = datetime.datetime.fromisoformat(d.pop("completedAt"))




        webhook_diagnostic_completed_event_data = cls(
            test_id=test_id,
            service_type=service_type,
            service_id=service_id,
            network=network,
            test_type=test_type,
            status=status,
            result=result,
            reason=reason,
            completed_at=completed_at,
        )


        webhook_diagnostic_completed_event_data.additional_properties = d
        return webhook_diagnostic_completed_event_data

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
