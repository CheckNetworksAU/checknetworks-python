from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.outage_procedures_source_type_1 import check_outage_procedures_source_type_1
from ..models.outage_procedures_source_type_1 import OutageProceduresSourceType1
from ..models.outage_procedures_source_type_2_type_1 import check_outage_procedures_source_type_2_type_1
from ..models.outage_procedures_source_type_2_type_1 import OutageProceduresSourceType2Type1
from ..models.outage_procedures_source_type_3_type_1 import check_outage_procedures_source_type_3_type_1
from ..models.outage_procedures_source_type_3_type_1 import OutageProceduresSourceType3Type1
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.outage_procedures_file_type_0 import OutageProceduresFileType0
  from ..models.outage_procedures_live_type_0 import OutageProceduresLiveType0
  from ..models.outage_procedures_wording import OutageProceduresWording





T = TypeVar("T", bound="OutageProcedures")



@_attrs_define
class OutageProcedures:
    """ Your outage procedures, under the Customer Communications for Outages
    Industry Standard 2024 (s19): how you tell end users and the public about
    an outage, and help people who need it urgently. Your end-user portal links
    to what you publish. It stays open while you have none published.

    You publish them one of three ways: your wording in our template, a PDF or
    a link. A PDF or a link is published as you send it. The template's wording
    is approved by a named person and published in the portal, at `portalUrl`.

    All three need a support phone number in your portal branding first
    (`supportPhone` on `/end-user-portal/branding`). What you have already
    published stays up without one.

        Attributes:
            source (None | OutageProceduresSourceType1 | OutageProceduresSourceType2Type1 |
                OutageProceduresSourceType3Type1): What is published now. Null while nothing is.
            published_at (datetime.datetime | None):
            link_url (None | str): The published link, when `source` is `link`.
            file (None | OutageProceduresFileType0): The published PDF, when `source` is `upload`.
            wording (OutageProceduresWording): One version of your wording for our template, with its approval.
            live (None | OutageProceduresLiveType0): The wording your end users see now. Null unless `source` is
                `template`. `wording` is your latest, kept whatever is published.
            changes_pending (bool): The wording has changes that wait to be approved and published.
            ready_to_publish (bool): The wording is complete and approved, and you have a support phone number.
            outstanding (list[str]): What stands between the wording and publishing it: a section with no
                text, no support phone number, or no approval. Of these, a PDF or a link
                needs only the support phone number.
            portal_url (str): The portal page where the wording is approved and published.
     """

    source: None | OutageProceduresSourceType1 | OutageProceduresSourceType2Type1 | OutageProceduresSourceType3Type1
    published_at: datetime.datetime | None
    link_url: None | str
    file: None | OutageProceduresFileType0
    wording: OutageProceduresWording
    live: None | OutageProceduresLiveType0
    changes_pending: bool
    ready_to_publish: bool
    outstanding: list[str]
    portal_url: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.outage_procedures_file_type_0 import OutageProceduresFileType0 # noqa: PLC0415
        from ..models.outage_procedures_live_type_0 import OutageProceduresLiveType0 # noqa: PLC0415
        from ..models.outage_procedures_wording import OutageProceduresWording # noqa: PLC0415
        source: None | str
        if isinstance(self.source, str):
            source = self.source
        elif isinstance(self.source, str):
            source = self.source
        elif isinstance(self.source, str):
            source = self.source
        else:
            source = self.source

        published_at: None | str
        if isinstance(self.published_at, datetime.datetime):
            published_at = self.published_at.isoformat()
        else:
            published_at = self.published_at

        link_url: None | str
        link_url = self.link_url

        file: dict[str, Any] | None
        if isinstance(self.file, OutageProceduresFileType0):
            file = self.file.to_dict()
        else:
            file = self.file

        wording = self.wording.to_dict()

        live: dict[str, Any] | None
        if isinstance(self.live, OutageProceduresLiveType0):
            live = self.live.to_dict()
        else:
            live = self.live

        changes_pending = self.changes_pending

        ready_to_publish = self.ready_to_publish

        outstanding = self.outstanding



        portal_url = self.portal_url


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "source": source,
            "publishedAt": published_at,
            "linkUrl": link_url,
            "file": file,
            "wording": wording,
            "live": live,
            "changesPending": changes_pending,
            "readyToPublish": ready_to_publish,
            "outstanding": outstanding,
            "portalUrl": portal_url,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.outage_procedures_file_type_0 import OutageProceduresFileType0 # noqa: PLC0415
        from ..models.outage_procedures_live_type_0 import OutageProceduresLiveType0 # noqa: PLC0415
        from ..models.outage_procedures_wording import OutageProceduresWording # noqa: PLC0415
        d = dict(src_dict)
        def _parse_source(data: object) -> None | OutageProceduresSourceType1 | OutageProceduresSourceType2Type1 | OutageProceduresSourceType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_type_1 = check_outage_procedures_source_type_1(data)



                return source_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_type_2_type_1 = check_outage_procedures_source_type_2_type_1(data)



                return source_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_type_3_type_1 = check_outage_procedures_source_type_3_type_1(data)



                return source_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OutageProceduresSourceType1 | OutageProceduresSourceType2Type1 | OutageProceduresSourceType3Type1, data)

        source = _parse_source(d.pop("source"))


        def _parse_published_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                published_at_type_0 = datetime.datetime.fromisoformat(data)



                return published_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        published_at = _parse_published_at(d.pop("publishedAt"))


        def _parse_link_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        link_url = _parse_link_url(d.pop("linkUrl"))


        def _parse_file(data: object) -> None | OutageProceduresFileType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                file_type_0 = OutageProceduresFileType0.from_dict(data)



                return file_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OutageProceduresFileType0, data)

        file = _parse_file(d.pop("file"))


        wording = OutageProceduresWording.from_dict(d.pop("wording"))




        def _parse_live(data: object) -> None | OutageProceduresLiveType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                live_type_0 = OutageProceduresLiveType0.from_dict(data)



                return live_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OutageProceduresLiveType0, data)

        live = _parse_live(d.pop("live"))


        changes_pending = d.pop("changesPending")

        ready_to_publish = d.pop("readyToPublish")

        outstanding = cast(list[str], d.pop("outstanding"))


        portal_url = d.pop("portalUrl")

        outage_procedures = cls(
            source=source,
            published_at=published_at,
            link_url=link_url,
            file=file,
            wording=wording,
            live=live,
            changes_pending=changes_pending,
            ready_to_publish=ready_to_publish,
            outstanding=outstanding,
            portal_url=portal_url,
        )


        outage_procedures.additional_properties = d
        return outage_procedures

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
