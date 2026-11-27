from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_radius_session_event_data_source import check_webhook_radius_session_event_data_source
from ..models.webhook_radius_session_event_data_source import WebhookRadiusSessionEventDataSource
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.data_radius_session import DataRadiusSession





T = TypeVar("T", bound="WebhookRadiusSessionEventData")



@_attrs_define
class WebhookRadiusSessionEventData:
    """ 
        Attributes:
            id (str): The RADIUS user reference. Example: USR123456789011.
            source (WebhookRadiusSessionEventDataSource):
            online (bool): Whether Opticomm reported a session up.
            retrieved_at (datetime.datetime): When Opticomm reported it.
            session (DataRadiusSession | None): The current session, as *Retrieve the Current Session* gives it. Null when
                nothing is connected.
            username (None | str | Unset):  Example: smith-family@example.net.au.
     """

    id: str
    source: WebhookRadiusSessionEventDataSource
    online: bool
    retrieved_at: datetime.datetime
    session: DataRadiusSession | None
    username: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.data_radius_session import DataRadiusSession # noqa: PLC0415
        id = self.id

        source: str = self.source

        online = self.online

        retrieved_at = self.retrieved_at.isoformat()

        session: dict[str, Any] | None
        if isinstance(self.session, DataRadiusSession):
            session = self.session.to_dict()
        else:
            session = self.session

        username: None | str | Unset
        if isinstance(self.username, Unset):
            username = UNSET
        else:
            username = self.username


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "source": source,
            "online": online,
            "retrievedAt": retrieved_at,
            "session": session,
        })
        if username is not UNSET:
            field_dict["username"] = username

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_radius_session import DataRadiusSession # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        source = check_webhook_radius_session_event_data_source(d.pop("source"))




        online = d.pop("online")

        retrieved_at = datetime.datetime.fromisoformat(d.pop("retrievedAt"))




        def _parse_session(data: object) -> DataRadiusSession | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                session_type_0 = DataRadiusSession.from_dict(data)



                return session_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataRadiusSession | None, data)

        session = _parse_session(d.pop("session"))


        def _parse_username(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        username = _parse_username(d.pop("username", UNSET))


        webhook_radius_session_event_data = cls(
            id=id,
            source=source,
            online=online,
            retrieved_at=retrieved_at,
            session=session,
            username=username,
        )


        webhook_radius_session_event_data.additional_properties = d
        return webhook_radius_session_event_data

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
