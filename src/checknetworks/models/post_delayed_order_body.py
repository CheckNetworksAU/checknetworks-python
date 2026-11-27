from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_type_type_1 import check_end_user_type_type_1
from ..models.end_user_type_type_1 import EndUserTypeType1
from ..models.end_user_type_type_2_type_1 import check_end_user_type_type_2_type_1
from ..models.end_user_type_type_2_type_1 import EndUserTypeType2Type1
from ..models.end_user_type_type_3_type_1 import check_end_user_type_type_3_type_1
from ..models.end_user_type_type_3_type_1 import EndUserTypeType3Type1
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.addons_type_0_item import AddonsType0Item





T = TypeVar("T", bound="PostDelayedOrderBody")



@_attrs_define
class PostDelayedOrderBody:
    """ 
        Attributes:
            end_user (None | str | Unset): Optional. The end user the service is for, by its public number. The service, its
                charges and its usage are then theirs, as for an order placed in the portal for them. It must be one of your end
                users and not archived. Any other number is a 422 and we place no order. Example: 100042.
            end_user_type (EndUserTypeType1 | EndUserTypeType2Type1 | EndUserTypeType3Type1 | None | Unset): Optional. What
                we tell the carrier the premises is. Left out, it is taken from the end user's own type, as the portal does.
            addons (list[AddonsType0Item] | None | Unset): Optional. The add-on products to sell with the service, each with
                a quantity. You can send only the add-ons the portal offers for the chosen plan. Any other is a 422. Left out,
                the order carries the plan's default add-ons, as the portal ticks them. An empty list carries none. Each starts
                billing when the carrier accepts the order.
            fibre_uplift (bool | Unset): (Optional) Makes the order a Fibre Uplift. That is an NFAS order onto a new NTD at
                a location whose qualification says `upliftAvailable`. We place it now with its `appointmentId`. Default: False.
            submit_timestamp (datetime.datetime | Unset): When to submit this order to nbn. It must be at least 15 minutes
                and no more than 30 days into the future.
                Send an ISO 8601 date-time with its UTC offset, for example `2026-12-01T09:00:00+11:00` or
                `2026-11-30T22:00:00Z`. A time without an offset is refused with a 422 naming the field.
                It is required unless you send `appointmentId`. When you do, we do not read it.
     """

    end_user: None | str | Unset = UNSET
    end_user_type: EndUserTypeType1 | EndUserTypeType2Type1 | EndUserTypeType3Type1 | None | Unset = UNSET
    addons: list[AddonsType0Item] | None | Unset = UNSET
    fibre_uplift: bool | Unset = False
    submit_timestamp: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.addons_type_0_item import AddonsType0Item # noqa: PLC0415
        end_user: None | str | Unset
        if isinstance(self.end_user, Unset):
            end_user = UNSET
        else:
            end_user = self.end_user

        end_user_type: None | str | Unset
        if isinstance(self.end_user_type, Unset):
            end_user_type = UNSET
        elif isinstance(self.end_user_type, str):
            end_user_type = self.end_user_type
        elif isinstance(self.end_user_type, str):
            end_user_type = self.end_user_type
        elif isinstance(self.end_user_type, str):
            end_user_type = self.end_user_type
        else:
            end_user_type = self.end_user_type

        addons: list[dict[str, Any]] | None | Unset
        if isinstance(self.addons, Unset):
            addons = UNSET
        elif isinstance(self.addons, list):
            addons = []
            for componentsschemasaddons_type_0_item_data in self.addons:
                componentsschemasaddons_type_0_item = componentsschemasaddons_type_0_item_data.to_dict()
                addons.append(componentsschemasaddons_type_0_item)


        else:
            addons = self.addons

        fibre_uplift = self.fibre_uplift

        submit_timestamp: str | Unset = UNSET
        if not isinstance(self.submit_timestamp, Unset):
            submit_timestamp = self.submit_timestamp.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if end_user_type is not UNSET:
            field_dict["endUserType"] = end_user_type
        if addons is not UNSET:
            field_dict["addons"] = addons
        if fibre_uplift is not UNSET:
            field_dict["fibreUplift"] = fibre_uplift
        if submit_timestamp is not UNSET:
            field_dict["submitTimestamp"] = submit_timestamp

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.addons_type_0_item import AddonsType0Item # noqa: PLC0415
        d = dict(src_dict)
        def _parse_end_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user = _parse_end_user(d.pop("endUser", UNSET))


        def _parse_end_user_type(data: object) -> EndUserTypeType1 | EndUserTypeType2Type1 | EndUserTypeType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemasend_user_type_type_1 = check_end_user_type_type_1(data)



                return componentsschemasend_user_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemasend_user_type_type_2_type_1 = check_end_user_type_type_2_type_1(data)



                return componentsschemasend_user_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemasend_user_type_type_3_type_1 = check_end_user_type_type_3_type_1(data)



                return componentsschemasend_user_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserTypeType1 | EndUserTypeType2Type1 | EndUserTypeType3Type1 | None | Unset, data)

        end_user_type = _parse_end_user_type(d.pop("endUserType", UNSET))


        def _parse_addons(data: object) -> list[AddonsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                componentsschemasaddons_type_0 = []
                _componentsschemasaddons_type_0 = data
                for componentsschemasaddons_type_0_item_data in (_componentsschemasaddons_type_0):
                    componentsschemasaddons_type_0_item = AddonsType0Item.from_dict(componentsschemasaddons_type_0_item_data)



                    componentsschemasaddons_type_0.append(componentsschemasaddons_type_0_item)

                return componentsschemasaddons_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AddonsType0Item] | None | Unset, data)

        addons = _parse_addons(d.pop("addons", UNSET))


        fibre_uplift = d.pop("fibreUplift", UNSET)

        _submit_timestamp = d.pop("submitTimestamp", UNSET)
        submit_timestamp: datetime.datetime | Unset
        if isinstance(_submit_timestamp,  Unset):
            submit_timestamp = UNSET
        else:
            submit_timestamp = datetime.datetime.fromisoformat(_submit_timestamp)




        post_delayed_order_body = cls(
            end_user=end_user,
            end_user_type=end_user_type,
            addons=addons,
            fibre_uplift=fibre_uplift,
            submit_timestamp=submit_timestamp,
        )


        post_delayed_order_body.additional_properties = d
        return post_delayed_order_body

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
