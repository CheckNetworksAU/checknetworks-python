from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_transfer_dispute_network import check_data_transfer_dispute_network
from ..models.data_transfer_dispute_network import DataTransferDisputeNetwork
from ..models.data_transfer_dispute_outcome_type_1 import check_data_transfer_dispute_outcome_type_1
from ..models.data_transfer_dispute_outcome_type_1 import DataTransferDisputeOutcomeType1
from ..models.data_transfer_dispute_outcome_type_2_type_1 import check_data_transfer_dispute_outcome_type_2_type_1
from ..models.data_transfer_dispute_outcome_type_2_type_1 import DataTransferDisputeOutcomeType2Type1
from ..models.data_transfer_dispute_outcome_type_3_type_1 import check_data_transfer_dispute_outcome_type_3_type_1
from ..models.data_transfer_dispute_outcome_type_3_type_1 import DataTransferDisputeOutcomeType3Type1
from ..models.data_transfer_dispute_status import check_data_transfer_dispute_status
from ..models.data_transfer_dispute_status import DataTransferDisputeStatus
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="DataTransferDispute")



@_attrs_define
class DataTransferDispute:
    """ A transfer away that you say your end user did not authorise, and its reversal.

        Attributes:
            id (UUID):
            status (DataTransferDisputeStatus): Where the dispute stands:

                - `raised`: we are passing it to the other provider.
                - `awaitingResponse`: they have it, and have not answered.
                - `invalid`: the transfer was not authorised, or is deemed not to be. Place the reversal by `reverseBy`.
                - `rejected`: they say your end user authorised it. The dispute is closed.
                - `reversing`: the reversal order is placed.
                - `reversed`: the service is back with you.
                - `expired`: 20 business days passed with no reversal placed.
                - `withdrawn`: you took the dispute back.
            service_id (str): The service you lost. Example: PRI000000045092.
            network (DataTransferDisputeNetwork):
            address (None | str): The service's address.
            reason (str): Why you disputed it.
            transferred_at (datetime.datetime): When the transfer completed.
            raised_at (datetime.datetime | None): When you disputed it.
            response_due_at (datetime.datetime | None): When the other provider should answer, four business hours after
                they received it. Null until they have it.
            deemed_invalid_at (datetime.datetime | None): When the transfer is deemed invalid if they have not rejected the
                dispute. Null until they have it.
            outcome (DataTransferDisputeOutcomeType1 | DataTransferDisputeOutcomeType2Type1 |
                DataTransferDisputeOutcomeType3Type1 | None): `confirmed` when they agree it was not authorised, `rejected` when
                they say it was, `deemed` when they did not answer in time, or null.
            reverse_by (datetime.date): The last day you can place the reversal, 20 business days after the transfer. It
                ends at midnight in Sydney.
            reversal_order_id (None | str): The reversal order, or null.
            reversed_at (datetime.datetime | None): When the service came back, or null.
     """

    id: UUID
    status: DataTransferDisputeStatus
    service_id: str
    network: DataTransferDisputeNetwork
    address: None | str
    reason: str
    transferred_at: datetime.datetime
    raised_at: datetime.datetime | None
    response_due_at: datetime.datetime | None
    deemed_invalid_at: datetime.datetime | None
    outcome: DataTransferDisputeOutcomeType1 | DataTransferDisputeOutcomeType2Type1 | DataTransferDisputeOutcomeType3Type1 | None
    reverse_by: datetime.date
    reversal_order_id: None | str
    reversed_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        status: str = self.status

        service_id = self.service_id

        network: str = self.network

        address: None | str
        address = self.address

        reason = self.reason

        transferred_at = self.transferred_at.isoformat()

        raised_at: None | str
        if isinstance(self.raised_at, datetime.datetime):
            raised_at = self.raised_at.isoformat()
        else:
            raised_at = self.raised_at

        response_due_at: None | str
        if isinstance(self.response_due_at, datetime.datetime):
            response_due_at = self.response_due_at.isoformat()
        else:
            response_due_at = self.response_due_at

        deemed_invalid_at: None | str
        if isinstance(self.deemed_invalid_at, datetime.datetime):
            deemed_invalid_at = self.deemed_invalid_at.isoformat()
        else:
            deemed_invalid_at = self.deemed_invalid_at

        outcome: None | str
        if isinstance(self.outcome, str):
            outcome = self.outcome
        elif isinstance(self.outcome, str):
            outcome = self.outcome
        elif isinstance(self.outcome, str):
            outcome = self.outcome
        else:
            outcome = self.outcome

        reverse_by = self.reverse_by.isoformat()

        reversal_order_id: None | str
        reversal_order_id = self.reversal_order_id

        reversed_at: None | str
        if isinstance(self.reversed_at, datetime.datetime):
            reversed_at = self.reversed_at.isoformat()
        else:
            reversed_at = self.reversed_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "status": status,
            "serviceId": service_id,
            "network": network,
            "address": address,
            "reason": reason,
            "transferredAt": transferred_at,
            "raisedAt": raised_at,
            "responseDueAt": response_due_at,
            "deemedInvalidAt": deemed_invalid_at,
            "outcome": outcome,
            "reverseBy": reverse_by,
            "reversalOrderId": reversal_order_id,
            "reversedAt": reversed_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        status = check_data_transfer_dispute_status(d.pop("status"))




        service_id = d.pop("serviceId")

        network = check_data_transfer_dispute_network(d.pop("network"))




        def _parse_address(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        address = _parse_address(d.pop("address"))


        reason = d.pop("reason")

        transferred_at = datetime.datetime.fromisoformat(d.pop("transferredAt"))




        def _parse_raised_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                raised_at_type_0 = datetime.datetime.fromisoformat(data)



                return raised_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        raised_at = _parse_raised_at(d.pop("raisedAt"))


        def _parse_response_due_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                response_due_at_type_0 = datetime.datetime.fromisoformat(data)



                return response_due_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        response_due_at = _parse_response_due_at(d.pop("responseDueAt"))


        def _parse_deemed_invalid_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                deemed_invalid_at_type_0 = datetime.datetime.fromisoformat(data)



                return deemed_invalid_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        deemed_invalid_at = _parse_deemed_invalid_at(d.pop("deemedInvalidAt"))


        def _parse_outcome(data: object) -> DataTransferDisputeOutcomeType1 | DataTransferDisputeOutcomeType2Type1 | DataTransferDisputeOutcomeType3Type1 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_type_1 = check_data_transfer_dispute_outcome_type_1(data)



                return outcome_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_type_2_type_1 = check_data_transfer_dispute_outcome_type_2_type_1(data)



                return outcome_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_type_3_type_1 = check_data_transfer_dispute_outcome_type_3_type_1(data)



                return outcome_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataTransferDisputeOutcomeType1 | DataTransferDisputeOutcomeType2Type1 | DataTransferDisputeOutcomeType3Type1 | None, data)

        outcome = _parse_outcome(d.pop("outcome"))


        reverse_by = datetime.date.fromisoformat(d.pop("reverseBy"))




        def _parse_reversal_order_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reversal_order_id = _parse_reversal_order_id(d.pop("reversalOrderId"))


        def _parse_reversed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reversed_at_type_0 = datetime.datetime.fromisoformat(data)



                return reversed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        reversed_at = _parse_reversed_at(d.pop("reversedAt"))


        data_transfer_dispute = cls(
            id=id,
            status=status,
            service_id=service_id,
            network=network,
            address=address,
            reason=reason,
            transferred_at=transferred_at,
            raised_at=raised_at,
            response_due_at=response_due_at,
            deemed_invalid_at=deemed_invalid_at,
            outcome=outcome,
            reverse_by=reverse_by,
            reversal_order_id=reversal_order_id,
            reversed_at=reversed_at,
        )


        data_transfer_dispute.additional_properties = d
        return data_transfer_dispute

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
