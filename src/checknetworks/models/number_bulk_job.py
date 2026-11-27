from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.number_bulk_job_action import check_number_bulk_job_action
from ..models.number_bulk_job_action import NumberBulkJobAction
from ..models.number_bulk_job_status import check_number_bulk_job_status
from ..models.number_bulk_job_status import NumberBulkJobStatus
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.number_bulk_job_results_item import NumberBulkJobResultsItem





T = TypeVar("T", bound="NumberBulkJob")



@_attrs_define
class NumberBulkJob:
    """ One bulk number change and what happened to each number.

        Attributes:
            job_id (UUID):
            action (NumberBulkJobAction):
            status (NumberBulkJobStatus): `done` once every number has its result. A release is then queued, and the number
                reads `releasing` until it is gone. `running` means the call is still working through the numbers. A job left
                `running` stopped part way because the call timed out, and `results` are the numbers it reached.
            created_at (datetime.datetime):
            done (int): How many numbers were changed, or for a release, asked for release.
            skipped (int): How many were left alone, each with its reason.
            failed (int): How many could not be changed just now. Try those again.
            results (list[NumberBulkJobResultsItem]): One per number, in the order sent.
     """

    job_id: UUID
    action: NumberBulkJobAction
    status: NumberBulkJobStatus
    created_at: datetime.datetime
    done: int
    skipped: int
    failed: int
    results: list[NumberBulkJobResultsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.number_bulk_job_results_item import NumberBulkJobResultsItem # noqa: PLC0415
        job_id = str(self.job_id)

        action: str = self.action

        status: str = self.status

        created_at = self.created_at.isoformat()

        done = self.done

        skipped = self.skipped

        failed = self.failed

        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "jobId": job_id,
            "action": action,
            "status": status,
            "createdAt": created_at,
            "done": done,
            "skipped": skipped,
            "failed": failed,
            "results": results,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.number_bulk_job_results_item import NumberBulkJobResultsItem # noqa: PLC0415
        d = dict(src_dict)
        job_id = UUID(d.pop("jobId"))




        action = check_number_bulk_job_action(d.pop("action"))




        status = check_number_bulk_job_status(d.pop("status"))




        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        done = d.pop("done")

        skipped = d.pop("skipped")

        failed = d.pop("failed")

        results = []
        _results = d.pop("results")
        for results_item_data in (_results):
            results_item = NumberBulkJobResultsItem.from_dict(results_item_data)



            results.append(results_item)


        number_bulk_job = cls(
            job_id=job_id,
            action=action,
            status=status,
            created_at=created_at,
            done=done,
            skipped=skipped,
            failed=failed,
            results=results,
        )


        number_bulk_job.additional_properties = d
        return number_bulk_job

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
