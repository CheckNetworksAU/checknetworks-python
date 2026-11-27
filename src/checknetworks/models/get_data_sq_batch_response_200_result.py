from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_sq_batch_status import check_data_sq_batch_status
from ..models.data_sq_batch_status import DataSqBatchStatus
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.data_sq_batch_counts import DataSqBatchCounts
  from ..models.get_data_sq_batch_response_200_result_rows import GetDataSqBatchResponse200ResultRows





T = TypeVar("T", bound="GetDataSqBatchResponse200Result")



@_attrs_define
class GetDataSqBatchResponse200Result:
    """ 
        Attributes:
            id (UUID): The batch's id.
            href (str): URL of this batch. Example:
                https://api.checknetworks.tools/v2/data/sq/batches/0b6f3c1e-5a4d-4d0e-9f7a-1c2b3d4e5f60.
            reference (None | str): Your name for the batch, as you sent it. A batch uploaded in the portal carries its file
                name. Example: Tender 2026-11.
            status (DataSqBatchStatus): `completed` once every row has its result. Rows are qualified one by one on our
                side, usually within minutes; poll this batch to follow it.
            counts (DataSqBatchCounts):
            created_at (datetime.datetime):
            updated_at (datetime.datetime):
            rows (GetDataSqBatchResponse200ResultRows): One page of the batch's rows.
     """

    id: UUID
    href: str
    reference: None | str
    status: DataSqBatchStatus
    counts: DataSqBatchCounts
    created_at: datetime.datetime
    updated_at: datetime.datetime
    rows: GetDataSqBatchResponse200ResultRows
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.data_sq_batch_counts import DataSqBatchCounts # noqa: PLC0415
        from ..models.get_data_sq_batch_response_200_result_rows import GetDataSqBatchResponse200ResultRows # noqa: PLC0415
        id = str(self.id)

        href = self.href

        reference: None | str
        reference = self.reference

        status: str = self.status

        counts = self.counts.to_dict()

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        rows = self.rows.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "href": href,
            "reference": reference,
            "status": status,
            "counts": counts,
            "createdAt": created_at,
            "updatedAt": updated_at,
            "rows": rows,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_sq_batch_counts import DataSqBatchCounts # noqa: PLC0415
        from ..models.get_data_sq_batch_response_200_result_rows import GetDataSqBatchResponse200ResultRows # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        href = d.pop("href")

        def _parse_reference(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reference = _parse_reference(d.pop("reference"))


        status = check_data_sq_batch_status(d.pop("status"))




        counts = DataSqBatchCounts.from_dict(d.pop("counts"))




        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))




        rows = GetDataSqBatchResponse200ResultRows.from_dict(d.pop("rows"))




        get_data_sq_batch_response_200_result = cls(
            id=id,
            href=href,
            reference=reference,
            status=status,
            counts=counts,
            created_at=created_at,
            updated_at=updated_at,
            rows=rows,
        )


        get_data_sq_batch_response_200_result.additional_properties = d
        return get_data_sq_batch_response_200_result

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
