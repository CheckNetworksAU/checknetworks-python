from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.api_export_format import ApiExportFormat
from ..models.api_export_format import check_api_export_format
from ..models.api_export_state import ApiExportState
from ..models.api_export_state import check_api_export_state
from ..models.api_export_type import ApiExportType
from ..models.api_export_type import check_api_export_type
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.api_export_filters import ApiExportFilters





T = TypeVar("T", bound="ApiExport")



@_attrs_define
class ApiExport:
    """ A background export, started with `POST /exports`. It shows the export's state. Once it is `ready`, it also shows
    the file's size, its row count and a signed link to download it. The webhook events carry the same fields without
    the link.

        Attributes:
            id (UUID): The export's id.
            type_ (ApiExportType): What it holds.
            format_ (ApiExportFormat):
            state (ApiExportState): `queued` until a worker picks it up, `running` while the file is written, then `ready`
                or `failed`.
            brand (None | UUID): The brand whose rows it holds, by its id from `GET /brands`. Null when it was started for
                every brand.
            from_ (datetime.datetime | None):
            to (datetime.datetime | None):
            filters (ApiExportFilters): The list filters it was started with.
            row_count (int | None): The rows in the file, once it is ready.
            size_bytes (int | None): The file's size in bytes, once it is ready.
            failure_reason (None | str): Why it failed, in words to act on. Null unless `failed`.
            created_at (datetime.datetime | None):
            finished_at (datetime.datetime | None):
            expires_at (datetime.datetime | None): When the file is removed, 91 days after it was ready.
            download_url (None | str | Unset): While the export is ready and kept, a signed link to the file. It is good for
                one hour and needs no token. Each read gives a new link. An expired link answers `403`. It is on the API's reads
                only, not in webhook events.
            download_url_expires_at (datetime.datetime | None | Unset): When `downloadUrl` stops working.
     """

    id: UUID
    type_: ApiExportType
    format_: ApiExportFormat
    state: ApiExportState
    brand: None | UUID
    from_: datetime.datetime | None
    to: datetime.datetime | None
    filters: ApiExportFilters
    row_count: int | None
    size_bytes: int | None
    failure_reason: None | str
    created_at: datetime.datetime | None
    finished_at: datetime.datetime | None
    expires_at: datetime.datetime | None
    download_url: None | str | Unset = UNSET
    download_url_expires_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.api_export_filters import ApiExportFilters # noqa: PLC0415
        id = str(self.id)

        type_: str = self.type_

        format_: str = self.format_

        state: str = self.state

        brand: None | str
        if isinstance(self.brand, UUID):
            brand = str(self.brand)
        else:
            brand = self.brand

        from_: None | str
        if isinstance(self.from_, datetime.datetime):
            from_ = self.from_.isoformat()
        else:
            from_ = self.from_

        to: None | str
        if isinstance(self.to, datetime.datetime):
            to = self.to.isoformat()
        else:
            to = self.to

        filters = self.filters.to_dict()

        row_count: int | None
        row_count = self.row_count

        size_bytes: int | None
        size_bytes = self.size_bytes

        failure_reason: None | str
        failure_reason = self.failure_reason

        created_at: None | str
        if isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        finished_at: None | str
        if isinstance(self.finished_at, datetime.datetime):
            finished_at = self.finished_at.isoformat()
        else:
            finished_at = self.finished_at

        expires_at: None | str
        if isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        download_url: None | str | Unset
        if isinstance(self.download_url, Unset):
            download_url = UNSET
        else:
            download_url = self.download_url

        download_url_expires_at: None | str | Unset
        if isinstance(self.download_url_expires_at, Unset):
            download_url_expires_at = UNSET
        elif isinstance(self.download_url_expires_at, datetime.datetime):
            download_url_expires_at = self.download_url_expires_at.isoformat()
        else:
            download_url_expires_at = self.download_url_expires_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "type": type_,
            "format": format_,
            "state": state,
            "brand": brand,
            "from": from_,
            "to": to,
            "filters": filters,
            "rowCount": row_count,
            "sizeBytes": size_bytes,
            "failureReason": failure_reason,
            "createdAt": created_at,
            "finishedAt": finished_at,
            "expiresAt": expires_at,
        })
        if download_url is not UNSET:
            field_dict["downloadUrl"] = download_url
        if download_url_expires_at is not UNSET:
            field_dict["downloadUrlExpiresAt"] = download_url_expires_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.api_export_filters import ApiExportFilters # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        type_ = check_api_export_type(d.pop("type"))




        format_ = check_api_export_format(d.pop("format"))




        state = check_api_export_state(d.pop("state"))




        def _parse_brand(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                brand_type_0 = UUID(data)



                return brand_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        brand = _parse_brand(d.pop("brand"))


        def _parse_from_(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                from_type_0 = datetime.datetime.fromisoformat(data)



                return from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        from_ = _parse_from_(d.pop("from"))


        def _parse_to(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                to_type_0 = datetime.datetime.fromisoformat(data)



                return to_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        to = _parse_to(d.pop("to"))


        filters = ApiExportFilters.from_dict(d.pop("filters"))




        def _parse_row_count(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        row_count = _parse_row_count(d.pop("rowCount"))


        def _parse_size_bytes(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        size_bytes = _parse_size_bytes(d.pop("sizeBytes"))


        def _parse_failure_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        failure_reason = _parse_failure_reason(d.pop("failureReason"))


        def _parse_created_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)



                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        created_at = _parse_created_at(d.pop("createdAt"))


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


        def _parse_expires_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)



                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        expires_at = _parse_expires_at(d.pop("expiresAt"))


        def _parse_download_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        download_url = _parse_download_url(d.pop("downloadUrl", UNSET))


        def _parse_download_url_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                download_url_expires_at_type_0 = datetime.datetime.fromisoformat(data)



                return download_url_expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        download_url_expires_at = _parse_download_url_expires_at(d.pop("downloadUrlExpiresAt", UNSET))


        api_export = cls(
            id=id,
            type_=type_,
            format_=format_,
            state=state,
            brand=brand,
            from_=from_,
            to=to,
            filters=filters,
            row_count=row_count,
            size_bytes=size_bytes,
            failure_reason=failure_reason,
            created_at=created_at,
            finished_at=finished_at,
            expires_at=expires_at,
            download_url=download_url,
            download_url_expires_at=download_url_expires_at,
        )


        api_export.additional_properties = d
        return api_export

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
