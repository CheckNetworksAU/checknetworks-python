from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_service_connection_problem_network import check_data_service_connection_problem_network
from ..models.data_service_connection_problem_network import DataServiceConnectionProblemNetwork
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.metadata import Metadata





T = TypeVar("T", bound="DataServiceConnectionProblem")



@_attrs_define
class DataServiceConnectionProblem:
    """ A live data service on the Connection Problems list: offline now, or dropping often, with when it was last connected
    and its dropouts in the last 24 hours.

        Attributes:
            id (str): The product reference, an NBN PRI or an Opticomm product. Example: PRI000123456789.
            href (str): Link to this service on the Check Networks API. Example:
                https://api.checknetworks.com.au/data/services/PRI000123456789.
            network (DataServiceConnectionProblemNetwork):
            service_id (None | str): The service reference on the network, such as an NBN AVC. Example: AVC000248080281.
            address (None | str): The service address. Example: 1 Example Street, Brisbane QLD 4000.
            end_user (None | str): The end user's public number, or null. Example: 100042.
            end_user_name (None | str): That end user's name, or null. Example: Acme Pty Ltd.
            online (bool): Whether the service has a session now. For a layer 2 handoff, whether a device was seen on it in
                the last 15 minutes. Example: False.
            last_connected_at (datetime.datetime | None): When a session was last heard, or null when none is in the records
                we keep. Example: 2026-12-10T03:14:00+00:00.
            dropouts (int): Sessions that ended in the last 24 hours, whatever ended them. Example: 5.
            external_ref (None | str | Unset): Your own reference for this object, such as your customer or job id. It saves
                you keeping a map from our ids to yours. It can be up to 64 letters, digits, `_`, `.` or `-`. It is unique on
                your account for each kind of object. Two trunks cannot share one, but a trunk and a ticket can, and so can a
                trunk and a VPN user. Trunks, residential lines, Teams Direct Routing services and Voice API applications count
                as one kind, so a trunk and a line cannot share one either. A port in takes one too, kept for the port. The
                list's `externalRef` filter matches it exactly. Set it on create or with PATCH, on create only for a port in, or
                on an SMS sender request when you ask for the sender. Send null to clear it. Null when none is set. Example:
                CUST-1042.
            metadata (Metadata | Unset): Your own key-value pairs on this object. You can set at most 20 keys. Each key can
                be up to 40 letters, digits, `_`, `.` or `-`. Each value is text of up to 255 characters. We store them and send
                them back on reads and webhooks. We never act on them. A map you send replaces the one we hold. Send `{}` or
                null to clear it. An empty object when none is set. Example: {'costCentre': 'BNE-04', 'salesRep': 'jlee'}.
     """

    id: str
    href: str
    network: DataServiceConnectionProblemNetwork
    service_id: None | str
    address: None | str
    end_user: None | str
    end_user_name: None | str
    online: bool
    last_connected_at: datetime.datetime | None
    dropouts: int
    external_ref: None | str | Unset = UNSET
    metadata: Metadata | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        id = self.id

        href = self.href

        network: str = self.network

        service_id: None | str
        service_id = self.service_id

        address: None | str
        address = self.address

        end_user: None | str
        end_user = self.end_user

        end_user_name: None | str
        end_user_name = self.end_user_name

        online = self.online

        last_connected_at: None | str
        if isinstance(self.last_connected_at, datetime.datetime):
            last_connected_at = self.last_connected_at.isoformat()
        else:
            last_connected_at = self.last_connected_at

        dropouts = self.dropouts

        external_ref: None | str | Unset
        if isinstance(self.external_ref, Unset):
            external_ref = UNSET
        else:
            external_ref = self.external_ref

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "href": href,
            "network": network,
            "serviceId": service_id,
            "address": address,
            "endUser": end_user,
            "endUserName": end_user_name,
            "online": online,
            "lastConnectedAt": last_connected_at,
            "dropouts": dropouts,
        })
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        href = d.pop("href")

        network = check_data_service_connection_problem_network(d.pop("network"))




        def _parse_service_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        service_id = _parse_service_id(d.pop("serviceId"))


        def _parse_address(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        address = _parse_address(d.pop("address"))


        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        def _parse_end_user_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user_name = _parse_end_user_name(d.pop("endUserName"))


        online = d.pop("online")

        def _parse_last_connected_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_connected_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_connected_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_connected_at = _parse_last_connected_at(d.pop("lastConnectedAt"))


        dropouts = d.pop("dropouts")

        def _parse_external_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_ref = _parse_external_ref(d.pop("externalRef", UNSET))


        _metadata = d.pop("metadata", UNSET)
        metadata: Metadata | Unset
        if isinstance(_metadata,  Unset):
            metadata = UNSET
        else:
            metadata = Metadata.from_dict(_metadata)




        data_service_connection_problem = cls(
            id=id,
            href=href,
            network=network,
            service_id=service_id,
            address=address,
            end_user=end_user,
            end_user_name=end_user_name,
            online=online,
            last_connected_at=last_connected_at,
            dropouts=dropouts,
            external_ref=external_ref,
            metadata=metadata,
        )


        data_service_connection_problem.additional_properties = d
        return data_service_connection_problem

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
