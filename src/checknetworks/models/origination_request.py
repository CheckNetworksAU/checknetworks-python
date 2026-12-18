from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.origination_request_source import check_origination_request_source
from ..models.origination_request_source import OriginationRequestSource
from ..models.origination_request_status import check_origination_request_status
from ..models.origination_request_status import OriginationRequestStatus
from ..models.origination_request_type import check_origination_request_type
from ..models.origination_request_type import OriginationRequestType
from typing import cast
import datetime






T = TypeVar("T", bound="OriginationRequest")



@_attrs_define
class OriginationRequest:
    """ A request to us about how calls that present one of your numbers as the caller ID, and arrive from another carrier,
    are treated. We review each one and decide it.

        Attributes:
            id (int): The request's id.
            number (str): The number, in E.164 without the plus. Example: 61755501234.
            type_ (OriginationRequestType): `externalOrigination` asks us to approve the number because you send calls from
                it through another provider, so it is not screened. `block` asks us to block it from originating, because it is
                being spoofed or never makes calls. Approved, a call presenting it from another carrier is refused.
            status (OriginationRequestStatus): Whether we have decided the request, and how.
            note (None | str): What you told us with the request.
            source (OriginationRequestSource): Where the request was made.
            created_at (datetime.datetime | None): When the request was made.
            reviewed_at (datetime.datetime | None): When we decided it. Null while it waits.
     """

    id: int
    number: str
    type_: OriginationRequestType
    status: OriginationRequestStatus
    note: None | str
    source: OriginationRequestSource
    created_at: datetime.datetime | None
    reviewed_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        number = self.number

        type_: str = self.type_

        status: str = self.status

        note: None | str
        note = self.note

        source: str = self.source

        created_at: None | str
        if isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        reviewed_at: None | str
        if isinstance(self.reviewed_at, datetime.datetime):
            reviewed_at = self.reviewed_at.isoformat()
        else:
            reviewed_at = self.reviewed_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "number": number,
            "type": type_,
            "status": status,
            "note": note,
            "source": source,
            "createdAt": created_at,
            "reviewedAt": reviewed_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        number = d.pop("number")

        type_ = check_origination_request_type(d.pop("type"))




        status = check_origination_request_status(d.pop("status"))




        def _parse_note(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        note = _parse_note(d.pop("note"))


        source = check_origination_request_source(d.pop("source"))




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


        def _parse_reviewed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reviewed_at_type_0 = datetime.datetime.fromisoformat(data)



                return reviewed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        reviewed_at = _parse_reviewed_at(d.pop("reviewedAt"))


        origination_request = cls(
            id=id,
            number=number,
            type_=type_,
            status=status,
            note=note,
            source=source,
            created_at=created_at,
            reviewed_at=reviewed_at,
        )


        origination_request.additional_properties = d
        return origination_request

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
