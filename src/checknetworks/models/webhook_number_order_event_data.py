from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_number_order_event_data_block_size import check_webhook_number_order_event_data_block_size
from ..models.webhook_number_order_event_data_block_size import WebhookNumberOrderEventDataBlockSize
from ..models.webhook_number_order_event_data_status import check_webhook_number_order_event_data_status
from ..models.webhook_number_order_event_data_status import WebhookNumberOrderEventDataStatus
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.metadata import Metadata





T = TypeVar("T", bound="WebhookNumberOrderEventData")



@_attrs_define
class WebhookNumberOrderEventData:
    """ 
        Attributes:
            order_id (UUID): The order's id, as `GET /numbers/orders/{orderId}` takes it.
            status (WebhookNumberOrderEventDataStatus):
            type_ (str): The number type ordered, as `POST /numbers` takes it. Example: fixed.
            block_size (WebhookNumberOrderEventDataBlockSize):
            spare (bool): True for numbers ordered to keep spare, on no trunk.
            numbers (list[str]): The numbers the order allocated, E.164 without `+`, as `GET /numbers/{number}` takes them.
                Empty on `number.orderFailed`. Example: ['61255501234'].
            trunk (None | str): The `sipUsername` of the trunk or Residential Line the numbers went on. Null for a spare
                order. Example: trunk123456.
            end_user (None | str): The end user's number: the one the order named in `endUser`, else the trunk's. Null when
                the numbers are your own. Example: 100042.
            external_ref (None | str): The `externalRef` you placed the order with. It is the reference you asked for, even
                when another number on your account took it before the order was allocated and the number was left without it.
                Null when the order had none. Example: CRM-NUM-1042.
            metadata (Metadata): Your own key-value pairs on this object. You can set at most 20 keys. Each key can be up to
                40 letters, digits, `_`, `.` or `-`. Each value is text of up to 255 characters. We store them and send them
                back on reads and webhooks. We never act on them. A map you send replaces the one we hold. Send `{}` or null to
                clear it. An empty object when none is set. Example: {'costCentre': 'BNE-04', 'salesRep': 'jlee'}.
            error (None | str): Why the order failed, in the words the order read gives. Null on `number.orderCompleted`.
     """

    order_id: UUID
    status: WebhookNumberOrderEventDataStatus
    type_: str
    block_size: WebhookNumberOrderEventDataBlockSize
    spare: bool
    numbers: list[str]
    trunk: None | str
    end_user: None | str
    external_ref: None | str
    metadata: Metadata
    error: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        order_id = str(self.order_id)

        status: str = self.status

        type_ = self.type_

        block_size: int = self.block_size

        spare = self.spare

        numbers = self.numbers



        trunk: None | str
        trunk = self.trunk

        end_user: None | str
        end_user = self.end_user

        external_ref: None | str
        external_ref = self.external_ref

        metadata = self.metadata.to_dict()

        error: None | str
        error = self.error


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "orderId": order_id,
            "status": status,
            "type": type_,
            "blockSize": block_size,
            "spare": spare,
            "numbers": numbers,
            "trunk": trunk,
            "endUser": end_user,
            "externalRef": external_ref,
            "metadata": metadata,
            "error": error,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        order_id = UUID(d.pop("orderId"))




        status = check_webhook_number_order_event_data_status(d.pop("status"))




        type_ = d.pop("type")

        block_size = check_webhook_number_order_event_data_block_size(d.pop("blockSize"))




        spare = d.pop("spare")

        numbers = cast(list[str], d.pop("numbers"))


        def _parse_trunk(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        trunk = _parse_trunk(d.pop("trunk"))


        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        def _parse_external_ref(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_ref = _parse_external_ref(d.pop("externalRef"))


        metadata = Metadata.from_dict(d.pop("metadata"))




        def _parse_error(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        error = _parse_error(d.pop("error"))


        webhook_number_order_event_data = cls(
            order_id=order_id,
            status=status,
            type_=type_,
            block_size=block_size,
            spare=spare,
            numbers=numbers,
            trunk=trunk,
            end_user=end_user,
            external_ref=external_ref,
            metadata=metadata,
            error=error,
        )


        webhook_number_order_event_data.additional_properties = d
        return webhook_number_order_event_data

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
