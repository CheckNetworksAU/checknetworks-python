from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="WebhookFilters")



@_attrs_define
class WebhookFilters:
    """ Limits an endpoint to some services or end users. We send an event about a service when its service is in
    `serviceIds` or its end user is in `endUserIds`. We send an event about no service or end user, such as an invoice,
    only when the endpoint names its type in `events`. `*` does not cover it. A ticket's events are about its end user,
    never its service, so a ticket with no end user counts as an event about neither. Empty lists, or no filters, mean
    every event the endpoint takes.

        Attributes:
            service_ids (list[str] | Unset): Services by the id their events carry in `data.serviceId`. That is a data
                service's id, a trunk's `sipUsername`, a transit or colocation uuid, or a fax plan's id (`data.faxPlanId` on a
                plan opened or closed). Example: ['AVC000123456789'].
            end_user_ids (list[str] | Unset): End users by number. Example: ['500001'].
     """

    service_ids: list[str] | Unset = UNSET
    end_user_ids: list[str] | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        service_ids: list[str] | Unset = UNSET
        if not isinstance(self.service_ids, Unset):
            service_ids = self.service_ids



        end_user_ids: list[str] | Unset = UNSET
        if not isinstance(self.end_user_ids, Unset):
            end_user_ids = self.end_user_ids




        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if service_ids is not UNSET:
            field_dict["serviceIds"] = service_ids
        if end_user_ids is not UNSET:
            field_dict["endUserIds"] = end_user_ids

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        service_ids = cast(list[str], d.pop("serviceIds", UNSET))


        end_user_ids = cast(list[str], d.pop("endUserIds", UNSET))


        webhook_filters = cls(
            service_ids=service_ids,
            end_user_ids=end_user_ids,
        )

        return webhook_filters

