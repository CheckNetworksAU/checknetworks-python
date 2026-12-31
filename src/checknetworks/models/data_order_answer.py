from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.transfer_authority import TransferAuthority





T = TypeVar("T", bound="DataOrderAnswer")



@_attrs_define
class DataOrderAnswer:
    """ What an order waiting for you needs. That is an appointment, or a port to take over. Send `appointmentId` or
    `resourceId`.

        Attributes:
            appointment_id (str | Unset): An appointment you reserved from the order's timeslots, from `GET
                /data/orders/{orderId}/timeslots`. On an NTD with no free port, a technician installs another NTD. Example:
                APT000000000000.
            resource_id (str | Unset): For an NTD with no free port, the port to take over. Take it from the Service
                Qualification's `resources`. Example: 1-UNI-D2.
            service_id (str | Unset): The service on that port, which this order takes over. On NBN it is the AVC. Example:
                AVC000123456789.
            customer_authority_date (datetime.date | Unset): The date the End User authorised you to take the service over.
                Required with `serviceId`. Example: 2026-10-28.
            transfer_information_given (bool | Unset): Must be `true` when this answer takes a service over: you have given
                the end customer the information about the transfer that the industry codes require. That is with `serviceId` on
                NBN, or with `resourceId` and `customerAuthorityDate` on Opticomm. On every network: the request is checked
                first; their service may be interrupted or change; their current provider may charge them; what happens when the
                last occupant's service is still at the address, and the proofs of occupancy accepted; how long it takes, and
                how they will know it is done; and who to contact. On NBN also: their service continues until it moves; a phone
                service on it is cancelled, and its numbers may be quarantined; open faults are closed; whether anyone needs
                access to the premises; no battery backup is offered; and not to have an older service disconnected until the
                NBN service works. Example: True.
            transfer_authority (TransferAuthority | Unset): Who authorised a transfer, and how you checked them. The
                Telecommunications Consumer Protections Code has this record kept for at least two years, so we keep it with the
                order. It is never sent to the carrier. Do not send ID document numbers.
     """

    appointment_id: str | Unset = UNSET
    resource_id: str | Unset = UNSET
    service_id: str | Unset = UNSET
    customer_authority_date: datetime.date | Unset = UNSET
    transfer_information_given: bool | Unset = UNSET
    transfer_authority: TransferAuthority | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.transfer_authority import TransferAuthority # noqa: PLC0415
        appointment_id = self.appointment_id

        resource_id = self.resource_id

        service_id = self.service_id

        customer_authority_date: str | Unset = UNSET
        if not isinstance(self.customer_authority_date, Unset):
            customer_authority_date = self.customer_authority_date.isoformat()

        transfer_information_given = self.transfer_information_given

        transfer_authority: dict[str, Any] | Unset = UNSET
        if not isinstance(self.transfer_authority, Unset):
            transfer_authority = self.transfer_authority.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if appointment_id is not UNSET:
            field_dict["appointmentId"] = appointment_id
        if resource_id is not UNSET:
            field_dict["resourceId"] = resource_id
        if service_id is not UNSET:
            field_dict["serviceId"] = service_id
        if customer_authority_date is not UNSET:
            field_dict["customerAuthorityDate"] = customer_authority_date
        if transfer_information_given is not UNSET:
            field_dict["transferInformationGiven"] = transfer_information_given
        if transfer_authority is not UNSET:
            field_dict["transferAuthority"] = transfer_authority

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.transfer_authority import TransferAuthority # noqa: PLC0415
        d = dict(src_dict)
        appointment_id = d.pop("appointmentId", UNSET)

        resource_id = d.pop("resourceId", UNSET)

        service_id = d.pop("serviceId", UNSET)

        _customer_authority_date = d.pop("customerAuthorityDate", UNSET)
        customer_authority_date: datetime.date | Unset
        if isinstance(_customer_authority_date,  Unset):
            customer_authority_date = UNSET
        else:
            customer_authority_date = datetime.date.fromisoformat(_customer_authority_date)




        transfer_information_given = d.pop("transferInformationGiven", UNSET)

        _transfer_authority = d.pop("transferAuthority", UNSET)
        transfer_authority: TransferAuthority | Unset
        if isinstance(_transfer_authority,  Unset):
            transfer_authority = UNSET
        else:
            transfer_authority = TransferAuthority.from_dict(_transfer_authority)




        data_order_answer = cls(
            appointment_id=appointment_id,
            resource_id=resource_id,
            service_id=service_id,
            customer_authority_date=customer_authority_date,
            transfer_information_given=transfer_information_given,
            transfer_authority=transfer_authority,
        )


        data_order_answer.additional_properties = d
        return data_order_answer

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
