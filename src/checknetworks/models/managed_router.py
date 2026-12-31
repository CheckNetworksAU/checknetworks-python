from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.managed_router_state import check_managed_router_state
from ..models.managed_router_state import ManagedRouterState
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.managed_router_action import ManagedRouterAction
  from ..models.managed_router_firmware_offered_item import ManagedRouterFirmwareOfferedItem
  from ..models.managed_router_model import ManagedRouterModel





T = TypeVar("T", bound="ManagedRouter")



@_attrs_define
class ManagedRouter:
    """ The end user's router on a data service, managed by us. The passwords are read with `GET
    /data/services/{ref}/router/passwords`.

        Attributes:
            id (UUID):  Example: 0e8d6b34-91c7-4f5a-b2d8-3a7f1c6e9d05.
            state (ManagedRouterState): `waiting` until a router first reports from the service. `online` while it reports
                on time. `not_heard_from` once it has gone quiet. `not_managed` when the router that reports is not one we
                manage. `stateReason` then says why. Example: online.
            state_reason (None | str): Why the router that reports is not managed. Null in every other state.
            added_at (datetime.datetime):
            model (ManagedRouterModel | None): The model it was added for, then the model that reports. Null when the model
                that reports is not one we manage.
            manufacturer (None | str): As the router reports it. Null until one reports. Example: Grandstream.
            product_class (None | str): The model, as the router reports it. Example: GWN7052.
            serial (None | str):
            firmware_version (None | str):  Example: 1.0.11.7.
            internet_address (None | str): The address the router reports on its internet side. Example: 203.0.113.24.
            first_contact_at (datetime.datetime | None):
            last_contact_at (datetime.datetime | None):
            wifi_name (str):  Example: WiFi-k7mq.
            management_url (str): The address a router reports to. An IPoE router is told it by our network. Type it into a
                PPPoE router's TR-069 settings, with `managementUsername` and its password. Example: http://10.255.40.2:7547/.
            management_username (str):  Example: cn-4f9k2m7qx1zc8bvd.
            firmware_offered (list[ManagedRouterFirmwareOfferedItem]): The versions this router can be updated to, the
                newest approved first.
            last_action (ManagedRouterAction | None): The last thing asked of it, and how that went. Null when nothing has
                been.
     """

    id: UUID
    state: ManagedRouterState
    state_reason: None | str
    added_at: datetime.datetime
    model: ManagedRouterModel | None
    manufacturer: None | str
    product_class: None | str
    serial: None | str
    firmware_version: None | str
    internet_address: None | str
    first_contact_at: datetime.datetime | None
    last_contact_at: datetime.datetime | None
    wifi_name: str
    management_url: str
    management_username: str
    firmware_offered: list[ManagedRouterFirmwareOfferedItem]
    last_action: ManagedRouterAction | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.managed_router_action import ManagedRouterAction # noqa: PLC0415
        from ..models.managed_router_firmware_offered_item import ManagedRouterFirmwareOfferedItem # noqa: PLC0415
        from ..models.managed_router_model import ManagedRouterModel # noqa: PLC0415
        id = str(self.id)

        state: str = self.state

        state_reason: None | str
        state_reason = self.state_reason

        added_at = self.added_at.isoformat()

        model: dict[str, Any] | None
        if isinstance(self.model, ManagedRouterModel):
            model = self.model.to_dict()
        else:
            model = self.model

        manufacturer: None | str
        manufacturer = self.manufacturer

        product_class: None | str
        product_class = self.product_class

        serial: None | str
        serial = self.serial

        firmware_version: None | str
        firmware_version = self.firmware_version

        internet_address: None | str
        internet_address = self.internet_address

        first_contact_at: None | str
        if isinstance(self.first_contact_at, datetime.datetime):
            first_contact_at = self.first_contact_at.isoformat()
        else:
            first_contact_at = self.first_contact_at

        last_contact_at: None | str
        if isinstance(self.last_contact_at, datetime.datetime):
            last_contact_at = self.last_contact_at.isoformat()
        else:
            last_contact_at = self.last_contact_at

        wifi_name = self.wifi_name

        management_url = self.management_url

        management_username = self.management_username

        firmware_offered = []
        for firmware_offered_item_data in self.firmware_offered:
            firmware_offered_item = firmware_offered_item_data.to_dict()
            firmware_offered.append(firmware_offered_item)



        last_action: dict[str, Any] | None
        if isinstance(self.last_action, ManagedRouterAction):
            last_action = self.last_action.to_dict()
        else:
            last_action = self.last_action


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "state": state,
            "stateReason": state_reason,
            "addedAt": added_at,
            "model": model,
            "manufacturer": manufacturer,
            "productClass": product_class,
            "serial": serial,
            "firmwareVersion": firmware_version,
            "internetAddress": internet_address,
            "firstContactAt": first_contact_at,
            "lastContactAt": last_contact_at,
            "wifiName": wifi_name,
            "managementUrl": management_url,
            "managementUsername": management_username,
            "firmwareOffered": firmware_offered,
            "lastAction": last_action,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.managed_router_action import ManagedRouterAction # noqa: PLC0415
        from ..models.managed_router_firmware_offered_item import ManagedRouterFirmwareOfferedItem # noqa: PLC0415
        from ..models.managed_router_model import ManagedRouterModel # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        state = check_managed_router_state(d.pop("state"))




        def _parse_state_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        state_reason = _parse_state_reason(d.pop("stateReason"))


        added_at = datetime.datetime.fromisoformat(d.pop("addedAt"))




        def _parse_model(data: object) -> ManagedRouterModel | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                model_type_0 = ManagedRouterModel.from_dict(data)



                return model_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ManagedRouterModel | None, data)

        model = _parse_model(d.pop("model"))


        def _parse_manufacturer(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        manufacturer = _parse_manufacturer(d.pop("manufacturer"))


        def _parse_product_class(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        product_class = _parse_product_class(d.pop("productClass"))


        def _parse_serial(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        serial = _parse_serial(d.pop("serial"))


        def _parse_firmware_version(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        firmware_version = _parse_firmware_version(d.pop("firmwareVersion"))


        def _parse_internet_address(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        internet_address = _parse_internet_address(d.pop("internetAddress"))


        def _parse_first_contact_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                first_contact_at_type_0 = datetime.datetime.fromisoformat(data)



                return first_contact_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        first_contact_at = _parse_first_contact_at(d.pop("firstContactAt"))


        def _parse_last_contact_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_contact_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_contact_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_contact_at = _parse_last_contact_at(d.pop("lastContactAt"))


        wifi_name = d.pop("wifiName")

        management_url = d.pop("managementUrl")

        management_username = d.pop("managementUsername")

        firmware_offered = []
        _firmware_offered = d.pop("firmwareOffered")
        for firmware_offered_item_data in (_firmware_offered):
            firmware_offered_item = ManagedRouterFirmwareOfferedItem.from_dict(firmware_offered_item_data)



            firmware_offered.append(firmware_offered_item)


        def _parse_last_action(data: object) -> ManagedRouterAction | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                last_action_type_0 = ManagedRouterAction.from_dict(data)



                return last_action_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ManagedRouterAction | None, data)

        last_action = _parse_last_action(d.pop("lastAction"))


        managed_router = cls(
            id=id,
            state=state,
            state_reason=state_reason,
            added_at=added_at,
            model=model,
            manufacturer=manufacturer,
            product_class=product_class,
            serial=serial,
            firmware_version=firmware_version,
            internet_address=internet_address,
            first_contact_at=first_contact_at,
            last_contact_at=last_contact_at,
            wifi_name=wifi_name,
            management_url=management_url,
            management_username=management_username,
            firmware_offered=firmware_offered,
            last_action=last_action,
        )


        managed_router.additional_properties = d
        return managed_router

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
