from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_port_body_route_type_type_1 import check_update_port_body_route_type_type_1
from ..models.update_port_body_route_type_type_1 import UpdatePortBodyRouteTypeType1
from ..models.update_port_body_route_type_type_2_type_1 import check_update_port_body_route_type_type_2_type_1
from ..models.update_port_body_route_type_type_2_type_1 import UpdatePortBodyRouteTypeType2Type1
from ..models.update_port_body_route_type_type_3_type_1 import check_update_port_body_route_type_type_3_type_1
from ..models.update_port_body_route_type_type_3_type_1 import UpdatePortBodyRouteTypeType3Type1
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.sms_choice_input_type_0 import SmsChoiceInputType0





T = TypeVar("T", bound="UpdatePortBody")



@_attrs_define
class UpdatePortBody:
    """ 
        Attributes:
            test_from (datetime.datetime | None | Unset):  Example: 2026-01-13T09:00:00+10:00.
            preferred_cutover_on (datetime.date | Unset):  Example: 2026-01-14.
            cutover_asap (bool | Unset):
            authority_on (datetime.date | Unset):  Example: 2026-01-05.
            route_type (None | Unset | UpdatePortBodyRouteTypeType1 | UpdatePortBodyRouteTypeType2Type1 |
                UpdatePortBodyRouteTypeType3Type1):
            route_target (None | str | Unset):
            trunk (str | Unset):  Example: acme-main.
            emergency_address_id (UUID | Unset):
            sms_delivery (None | SmsChoiceInputType0 | Unset): Where a mobile number's inbound SMS go once it is live, with
                the fields and rules of `smsDelivery` on `PATCH /numbers/{number}`. We check it now, keep it, and set it on the
                number when it is live. Left out, or `method: null`, messages are received and stored but not forwarded. For
                Australian mobile numbers only: a method for any other number is a `422`.
     """

    test_from: datetime.datetime | None | Unset = UNSET
    preferred_cutover_on: datetime.date | Unset = UNSET
    cutover_asap: bool | Unset = UNSET
    authority_on: datetime.date | Unset = UNSET
    route_type: None | Unset | UpdatePortBodyRouteTypeType1 | UpdatePortBodyRouteTypeType2Type1 | UpdatePortBodyRouteTypeType3Type1 = UNSET
    route_target: None | str | Unset = UNSET
    trunk: str | Unset = UNSET
    emergency_address_id: UUID | Unset = UNSET
    sms_delivery: None | SmsChoiceInputType0 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.sms_choice_input_type_0 import SmsChoiceInputType0 # noqa: PLC0415
        test_from: None | str | Unset
        if isinstance(self.test_from, Unset):
            test_from = UNSET
        elif isinstance(self.test_from, datetime.datetime):
            test_from = self.test_from.isoformat()
        else:
            test_from = self.test_from

        preferred_cutover_on: str | Unset = UNSET
        if not isinstance(self.preferred_cutover_on, Unset):
            preferred_cutover_on = self.preferred_cutover_on.isoformat()

        cutover_asap = self.cutover_asap

        authority_on: str | Unset = UNSET
        if not isinstance(self.authority_on, Unset):
            authority_on = self.authority_on.isoformat()

        route_type: None | str | Unset
        if isinstance(self.route_type, Unset):
            route_type = UNSET
        elif isinstance(self.route_type, str):
            route_type = self.route_type
        elif isinstance(self.route_type, str):
            route_type = self.route_type
        elif isinstance(self.route_type, str):
            route_type = self.route_type
        else:
            route_type = self.route_type

        route_target: None | str | Unset
        if isinstance(self.route_target, Unset):
            route_target = UNSET
        else:
            route_target = self.route_target

        trunk = self.trunk

        emergency_address_id: str | Unset = UNSET
        if not isinstance(self.emergency_address_id, Unset):
            emergency_address_id = str(self.emergency_address_id)

        sms_delivery: dict[str, Any] | None | Unset
        if isinstance(self.sms_delivery, Unset):
            sms_delivery = UNSET
        elif isinstance(self.sms_delivery, SmsChoiceInputType0):
            sms_delivery = self.sms_delivery.to_dict()
        else:
            sms_delivery = self.sms_delivery


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if test_from is not UNSET:
            field_dict["testFrom"] = test_from
        if preferred_cutover_on is not UNSET:
            field_dict["preferredCutoverOn"] = preferred_cutover_on
        if cutover_asap is not UNSET:
            field_dict["cutoverAsap"] = cutover_asap
        if authority_on is not UNSET:
            field_dict["authorityOn"] = authority_on
        if route_type is not UNSET:
            field_dict["routeType"] = route_type
        if route_target is not UNSET:
            field_dict["routeTarget"] = route_target
        if trunk is not UNSET:
            field_dict["trunk"] = trunk
        if emergency_address_id is not UNSET:
            field_dict["emergencyAddressId"] = emergency_address_id
        if sms_delivery is not UNSET:
            field_dict["smsDelivery"] = sms_delivery

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sms_choice_input_type_0 import SmsChoiceInputType0 # noqa: PLC0415
        d = dict(src_dict)
        def _parse_test_from(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                test_from_type_0 = datetime.datetime.fromisoformat(data)



                return test_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        test_from = _parse_test_from(d.pop("testFrom", UNSET))


        _preferred_cutover_on = d.pop("preferredCutoverOn", UNSET)
        preferred_cutover_on: datetime.date | Unset
        if isinstance(_preferred_cutover_on,  Unset):
            preferred_cutover_on = UNSET
        else:
            preferred_cutover_on = datetime.date.fromisoformat(_preferred_cutover_on)




        cutover_asap = d.pop("cutoverAsap", UNSET)

        _authority_on = d.pop("authorityOn", UNSET)
        authority_on: datetime.date | Unset
        if isinstance(_authority_on,  Unset):
            authority_on = UNSET
        else:
            authority_on = datetime.date.fromisoformat(_authority_on)




        def _parse_route_type(data: object) -> None | Unset | UpdatePortBodyRouteTypeType1 | UpdatePortBodyRouteTypeType2Type1 | UpdatePortBodyRouteTypeType3Type1:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                route_type_type_1 = check_update_port_body_route_type_type_1(data)



                return route_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                route_type_type_2_type_1 = check_update_port_body_route_type_type_2_type_1(data)



                return route_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                route_type_type_3_type_1 = check_update_port_body_route_type_type_3_type_1(data)



                return route_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdatePortBodyRouteTypeType1 | UpdatePortBodyRouteTypeType2Type1 | UpdatePortBodyRouteTypeType3Type1, data)

        route_type = _parse_route_type(d.pop("routeType", UNSET))


        def _parse_route_target(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        route_target = _parse_route_target(d.pop("routeTarget", UNSET))


        trunk = d.pop("trunk", UNSET)

        _emergency_address_id = d.pop("emergencyAddressId", UNSET)
        emergency_address_id: UUID | Unset
        if isinstance(_emergency_address_id,  Unset):
            emergency_address_id = UNSET
        else:
            emergency_address_id = UUID(_emergency_address_id)




        def _parse_sms_delivery(data: object) -> None | SmsChoiceInputType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_sms_choice_input_type_0 = SmsChoiceInputType0.from_dict(data)



                return componentsschemas_sms_choice_input_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SmsChoiceInputType0 | Unset, data)

        sms_delivery = _parse_sms_delivery(d.pop("smsDelivery", UNSET))


        update_port_body = cls(
            test_from=test_from,
            preferred_cutover_on=preferred_cutover_on,
            cutover_asap=cutover_asap,
            authority_on=authority_on,
            route_type=route_type,
            route_target=route_target,
            trunk=trunk,
            emergency_address_id=emergency_address_id,
            sms_delivery=sms_delivery,
        )


        update_port_body.additional_properties = d
        return update_port_body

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
