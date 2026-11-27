from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_import_status import check_end_user_import_status
from ..models.end_user_import_status import EndUserImportStatus
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="EndUserImport")



@_attrs_define
class EndUserImport:
    """ One end-user import, as the portal's Import page lists it. The counts are
    null while it is `processing`. A `failed` import stopped part-way. Its
    counts are of the rows it wrote, and the rest of the `total` were not run.

        Attributes:
            id (UUID): The import's id.
            status (EndUserImportStatus): `processing` while it is on the queue, then `finished`. It is `failed`
                when its run stopped part-way, or had not started an hour after we
                queued it, in which case we wrote nothing. Import the rows not run
                again. We skip those already made as duplicates.
            source (str): Where it was sent from. It is `api`, or `wholesale` for the portal. Example: api.
            filename (None | str): The file's name, or null for rows sent as JSON.
            total (int): The rows read from the file.
            created (int | None): End users made.
            skipped (int | None): Rows passed over as duplicates of an end user already there, or of a row earlier in the
                file.
            failed (int | None): Rows we did not make because a check failed or an unexpected error occurred. A check fails
                for a missing name, a business with no business name, a bad email, or an invite with no email.
            created_at (datetime.datetime):
            finished_at (datetime.datetime | None):
     """

    id: UUID
    status: EndUserImportStatus
    source: str
    filename: None | str
    total: int
    created: int | None
    skipped: int | None
    failed: int | None
    created_at: datetime.datetime
    finished_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        status: str = self.status

        source = self.source

        filename: None | str
        filename = self.filename

        total = self.total

        created: int | None
        created = self.created

        skipped: int | None
        skipped = self.skipped

        failed: int | None
        failed = self.failed

        created_at = self.created_at.isoformat()

        finished_at: None | str
        if isinstance(self.finished_at, datetime.datetime):
            finished_at = self.finished_at.isoformat()
        else:
            finished_at = self.finished_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "status": status,
            "source": source,
            "filename": filename,
            "total": total,
            "created": created,
            "skipped": skipped,
            "failed": failed,
            "createdAt": created_at,
            "finishedAt": finished_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        status = check_end_user_import_status(d.pop("status"))




        source = d.pop("source")

        def _parse_filename(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        filename = _parse_filename(d.pop("filename"))


        total = d.pop("total")

        def _parse_created(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        created = _parse_created(d.pop("created"))


        def _parse_skipped(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        skipped = _parse_skipped(d.pop("skipped"))


        def _parse_failed(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        failed = _parse_failed(d.pop("failed"))


        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        def _parse_finished_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                finished_at_type_0 = datetime.datetime.fromisoformat(data)



                return finished_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        finished_at = _parse_finished_at(d.pop("finishedAt"))


        end_user_import = cls(
            id=id,
            status=status,
            source=source,
            filename=filename,
            total=total,
            created=created,
            skipped=skipped,
            failed=failed,
            created_at=created_at,
            finished_at=finished_at,
        )


        end_user_import.additional_properties = d
        return end_user_import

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
