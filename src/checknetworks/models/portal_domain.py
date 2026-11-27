from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.portal_domain_status import check_portal_domain_status
from ..models.portal_domain_status import PortalDomainStatus
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.portal_domain_records_item import PortalDomainRecordsItem





T = TypeVar("T", bound="PortalDomain")



@_attrs_define
class PortalDomain:
    """ The end-user portal's custom domain: the hostname claimed, the DNS records
    to publish for it, and where its verification stands.

        Attributes:
            domain (str):  Example: portal.yourbrand.com.au.
            status (PortalDomainStatus): `pending` until both records check out; `verified` once they have and
                the portal answers on the domain; `failed` when the claim expired
                unverified (claim the domain again for a new TXT record).
            live (bool): Whether the end-user portal is served on this domain now.
            records (list[PortalDomainRecordsItem]): The records to publish at your DNS host.
            checked_at (datetime.datetime | None): When the records were last checked.
            check_error (None | str): What the last check found missing.
            verified_at (datetime.datetime | None):
            expires_at (datetime.datetime | None): When an unverified claim stops holding the domain (seven days after
                it was made). Null once verified.
     """

    domain: str
    status: PortalDomainStatus
    live: bool
    records: list[PortalDomainRecordsItem]
    checked_at: datetime.datetime | None
    check_error: None | str
    verified_at: datetime.datetime | None
    expires_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.portal_domain_records_item import PortalDomainRecordsItem # noqa: PLC0415
        domain = self.domain

        status: str = self.status

        live = self.live

        records = []
        for records_item_data in self.records:
            records_item = records_item_data.to_dict()
            records.append(records_item)



        checked_at: None | str
        if isinstance(self.checked_at, datetime.datetime):
            checked_at = self.checked_at.isoformat()
        else:
            checked_at = self.checked_at

        check_error: None | str
        check_error = self.check_error

        verified_at: None | str
        if isinstance(self.verified_at, datetime.datetime):
            verified_at = self.verified_at.isoformat()
        else:
            verified_at = self.verified_at

        expires_at: None | str
        if isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "domain": domain,
            "status": status,
            "live": live,
            "records": records,
            "checkedAt": checked_at,
            "checkError": check_error,
            "verifiedAt": verified_at,
            "expiresAt": expires_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.portal_domain_records_item import PortalDomainRecordsItem # noqa: PLC0415
        d = dict(src_dict)
        domain = d.pop("domain")

        status = check_portal_domain_status(d.pop("status"))




        live = d.pop("live")

        records = []
        _records = d.pop("records")
        for records_item_data in (_records):
            records_item = PortalDomainRecordsItem.from_dict(records_item_data)



            records.append(records_item)


        def _parse_checked_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                checked_at_type_0 = datetime.datetime.fromisoformat(data)



                return checked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        checked_at = _parse_checked_at(d.pop("checkedAt"))


        def _parse_check_error(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        check_error = _parse_check_error(d.pop("checkError"))


        def _parse_verified_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                verified_at_type_0 = datetime.datetime.fromisoformat(data)



                return verified_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        verified_at = _parse_verified_at(d.pop("verifiedAt"))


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


        portal_domain = cls(
            domain=domain,
            status=status,
            live=live,
            records=records,
            checked_at=checked_at,
            check_error=check_error,
            verified_at=verified_at,
            expires_at=expires_at,
        )


        portal_domain.additional_properties = d
        return portal_domain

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
