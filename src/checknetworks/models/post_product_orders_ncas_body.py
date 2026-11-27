from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_product_orders_ncas_body_installation_workforce import check_post_product_orders_ncas_body_installation_workforce
from ..models.post_product_orders_ncas_body_installation_workforce import PostProductOrdersNcasBodyInstallationWorkforce
from ..models.post_product_orders_ncas_body_transfer_type import check_post_product_orders_ncas_body_transfer_type
from ..models.post_product_orders_ncas_body_transfer_type import PostProductOrdersNcasBodyTransferType
from ..models.post_product_orders_ncas_body_vlan_mode import check_post_product_orders_ncas_body_vlan_mode
from ..models.post_product_orders_ncas_body_vlan_mode import PostProductOrdersNcasBodyVlanMode
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="PostProductOrdersNcasBody")



@_attrs_define
class PostProductOrdersNcasBody:
    """ 
        Attributes:
            loc_id (str): The NBN Location ID for the premises the order is for.
            bandwidth_product_sku (str): Product SKU of the Bandwidth Product being ordered.
                This controls which Service Layer (Layer 2 or Layer 3) this Order can be Provisioned with.
                Use the Product Qualification > Eligible Bandwidth Products API to find selectable options for the Location (LOC
                #)
            order_reference (str): Your Reference Number for this order. Max of 35 characters.
                Only alphabetic characters ("a-Z"), numbers ("0-9"), underscores ("_"), hyphens ("-") and periods (".") are
                allowed.

                EXAMPLES:
                 - "New.Foo_BAR-2020-09-20"
                 - "ExampleCompanyName"
                 - "JaneCitizen-123456"
                 - "Reseller.EndUser.123456"
            copper_pair_id (str): The copper pair (CPI #) this order runs over, or "NEW" to
                order a new line.

                Use the Service Qualification API to see the pairs at the
                premises. "NEW" is not accepted where the premises already has
                a spare pair — the existing one must be used.
            informed_consent (bool): Verification that the End User has provided Informed Consent for this order to be
                placed.
            restoration_sla_sku (str | Unset): (Optional) Product SKU of the Service Restoration SLA.
                If omitted, the Standard SLA ("NBN-SLA-TC4-STD") is applied.
                Indicates how quick NBN responds should this service be affected by an issue, depending upon the SLA Region.
                Response times are Business Hours unless a (24/7) SLA is selected.
                Enhanced or Premium SLAs may incur an additional monthly cost.
                Bundled SLA Product SKUs will only be accepted when provided with an eligible Bandwidth Product SKU.
                Use the Product Qualification > Eligible Restoration SLA Products API to find selectable options for the
                Location (LOC #).
            end_user_ref (str | Unset): NOT ACCEPTED: supplying this field returns 422. The platform assigns the End User;
                this API has no End User (Party) records.
                The Reference (EUP #) of the End User to associate this Order to.

                EXAMPLES:
                 - "EUP000000000000"
            priority_assist (bool | Unset): (Optional) Whether Priority Assistance is required.
                Defaults to "false" if value not set.
                Only specify "true" where the end user is eligible for a Downstream Priority Assistance Service in accordance
                with NBN Co's Wholesale Broadband Agreement.
                "true" is accepted only for a customer on our Priority Assistance register (the end user named in `endUser`, or
                when none is named the account or your own end user, never another end user's); otherwise the order is refused
                with a 422 on `priorityAssist` before anything is drafted. Default: False.
            end_user (str | Unset): (Optional) Ours, not the carrier's `endUserRef`: the number of the end user the order is
                for, as `POST /data/orders` takes it. The order and its service are that end user's. With `priorityAssist` true
                it is that end user's registration that counts; an end user that is not this account's is refused with a 422 on
                `priorityAssist`, or on `endUser` without the flag.
            appointment_id (str | Unset): (Conditional) NBN Appointment ID to attach to this order.

                Service Class 13 and 33: no appointment — unless you are
                ordering a new line ("NEW") because every pair at the premises
                is in use.

                Service Class 12 Active without a central splitter: an
                appointment with Demand Type "Non EU Jumper Only" — the work is
                at the exchange, not the premises.

                Every other case: an appointment with Demand Type
                "Standard Install".
            transfer_type (PostProductOrdersNcasBodyTransferType | Unset): (Conditional) Service Transfer Type.
                Only applicable to, and is mandatory for Service Transfers.
                 - "Service Transfer" - transfer an existing nbn service from another provider to you.
                 - "Service Transfer Reversal" - recover an existing service that was incorrectly transferred away from you.
                 - "Connect Outstanding" - connect a new service over a line that still has an existing active service not
                controlled by the End User.  This requires time to legally cancel the existing service.
            occupancy_document_id (UUID | Unset): (Optional, ours) On a Connect Outstanding, the `id` of a proof of
                occupancy uploaded with `POST /data/occupancy-documents`: evidence that the End User occupies the premises. It
                is kept with the order and used by that order only: a retry with the same `orderReference` may name it again.
                Another account's, or one another order used, is a 422.
            service_ref (str | Unset): (Conditional) Service ID (AVC #) for Service Transfer.
                Only applicable to, and is mandatory for, Service Transfers.

                IMPORTANT > Validate the AVC # against the CPI # or NTD + UNI Port using the SQ Single Site API first.
            customer_authority_date (datetime.date | datetime.datetime | Unset): (Conditional) Date the Customer authorised
                this order, as `YYYY-MM-DD` (a date-time is read as its date). Must be within the last 45 calendar days only.
                This is only applicable to Service Transfers and required if `transferType` is "Service Transfer" or "Connect
                Outstanding".
            pots_interconnect (str | Unset): (Conditional) The Full National Number (FNN) or Unconditioned
                Local Loop (ULL) of the phone service being transitioned, also
                called the Transition Service Identifier.

                Required for a Service Class 12 Active line. Must NOT be
                supplied for a Service Class 13 or 34 line, or for an Inactive
                Service Class 12, 31, 32 or 33 line.
            installation_workforce (PostProductOrdersNcasBodyInstallationWorkforce | Unset): (Conditional) Who performs the
                installation.

                "NBN Co Install End User" is only available at a Service Class
                33 premises. Everywhere else an installation is required, it
                is "NBN Co Install" — a technician attends.
            install_option_central_splitter (bool | Unset): (Optional) Install a central splitter.

                Only applicable to a Service Class 12 line, and rare even
                there. Defaults to false.
                 Default: False.
            vlan_mode (PostProductOrdersNcasBodyVlanMode | Unset): (Optional) The VLAN Mode determines which Product
                Template will be used when ordering this connection.

                IMPORTANT> Do not specify unless explicitly needed.

                When this field is not specified, "Default-Mapped" will be the assumed value.
                Intended mainly for transitioning existing "Tagged" PPPoE services without needing to change the client CPE
                configuration.

                IMPORTANT> You cannot change this value with a Modify Order. Instead, the service must be cancelled and
                reordered, potentially bringing the service down for 24-48 hours.
            uni_vlan_id (int | Unset): (Conditional) Required if `vlanMode` is "Tagged"
                The UNI VLAN ID # used to tag the service traffic.
                The value should be between 1 and 4094.
     """

    loc_id: str
    bandwidth_product_sku: str
    order_reference: str
    copper_pair_id: str
    informed_consent: bool
    restoration_sla_sku: str | Unset = UNSET
    end_user_ref: str | Unset = UNSET
    priority_assist: bool | Unset = False
    end_user: str | Unset = UNSET
    appointment_id: str | Unset = UNSET
    transfer_type: PostProductOrdersNcasBodyTransferType | Unset = UNSET
    occupancy_document_id: UUID | Unset = UNSET
    service_ref: str | Unset = UNSET
    customer_authority_date: datetime.date | datetime.datetime | Unset = UNSET
    pots_interconnect: str | Unset = UNSET
    installation_workforce: PostProductOrdersNcasBodyInstallationWorkforce | Unset = UNSET
    install_option_central_splitter: bool | Unset = False
    vlan_mode: PostProductOrdersNcasBodyVlanMode | Unset = UNSET
    uni_vlan_id: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        loc_id = self.loc_id

        bandwidth_product_sku = self.bandwidth_product_sku

        order_reference = self.order_reference

        copper_pair_id = self.copper_pair_id

        informed_consent = self.informed_consent

        restoration_sla_sku = self.restoration_sla_sku

        end_user_ref = self.end_user_ref

        priority_assist = self.priority_assist

        end_user = self.end_user

        appointment_id = self.appointment_id

        transfer_type: str | Unset = UNSET
        if not isinstance(self.transfer_type, Unset):
            transfer_type = self.transfer_type


        occupancy_document_id: str | Unset = UNSET
        if not isinstance(self.occupancy_document_id, Unset):
            occupancy_document_id = str(self.occupancy_document_id)

        service_ref = self.service_ref

        customer_authority_date: str | Unset
        if isinstance(self.customer_authority_date, Unset):
            customer_authority_date = UNSET
        elif isinstance(self.customer_authority_date, datetime.date):
            customer_authority_date = self.customer_authority_date.isoformat()
        else:
            customer_authority_date = self.customer_authority_date.isoformat()


        pots_interconnect = self.pots_interconnect

        installation_workforce: str | Unset = UNSET
        if not isinstance(self.installation_workforce, Unset):
            installation_workforce = self.installation_workforce


        install_option_central_splitter = self.install_option_central_splitter

        vlan_mode: str | Unset = UNSET
        if not isinstance(self.vlan_mode, Unset):
            vlan_mode = self.vlan_mode


        uni_vlan_id = self.uni_vlan_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "locId": loc_id,
            "bandwidthProductSku": bandwidth_product_sku,
            "orderReference": order_reference,
            "copperPairId": copper_pair_id,
            "informedConsent": informed_consent,
        })
        if restoration_sla_sku is not UNSET:
            field_dict["restorationSlaSku"] = restoration_sla_sku
        if end_user_ref is not UNSET:
            field_dict["endUserRef"] = end_user_ref
        if priority_assist is not UNSET:
            field_dict["priorityAssist"] = priority_assist
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if appointment_id is not UNSET:
            field_dict["appointmentId"] = appointment_id
        if transfer_type is not UNSET:
            field_dict["transferType"] = transfer_type
        if occupancy_document_id is not UNSET:
            field_dict["occupancyDocumentId"] = occupancy_document_id
        if service_ref is not UNSET:
            field_dict["serviceRef"] = service_ref
        if customer_authority_date is not UNSET:
            field_dict["customerAuthorityDate"] = customer_authority_date
        if pots_interconnect is not UNSET:
            field_dict["potsInterconnect"] = pots_interconnect
        if installation_workforce is not UNSET:
            field_dict["installationWorkforce"] = installation_workforce
        if install_option_central_splitter is not UNSET:
            field_dict["installOptionCentralSplitter"] = install_option_central_splitter
        if vlan_mode is not UNSET:
            field_dict["vlanMode"] = vlan_mode
        if uni_vlan_id is not UNSET:
            field_dict["uniVlanId"] = uni_vlan_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        loc_id = d.pop("locId")

        bandwidth_product_sku = d.pop("bandwidthProductSku")

        order_reference = d.pop("orderReference")

        copper_pair_id = d.pop("copperPairId")

        informed_consent = d.pop("informedConsent")

        restoration_sla_sku = d.pop("restorationSlaSku", UNSET)

        end_user_ref = d.pop("endUserRef", UNSET)

        priority_assist = d.pop("priorityAssist", UNSET)

        end_user = d.pop("endUser", UNSET)

        appointment_id = d.pop("appointmentId", UNSET)

        _transfer_type = d.pop("transferType", UNSET)
        transfer_type: PostProductOrdersNcasBodyTransferType | Unset
        if isinstance(_transfer_type,  Unset):
            transfer_type = UNSET
        else:
            transfer_type = check_post_product_orders_ncas_body_transfer_type(_transfer_type)




        _occupancy_document_id = d.pop("occupancyDocumentId", UNSET)
        occupancy_document_id: UUID | Unset
        if isinstance(_occupancy_document_id,  Unset):
            occupancy_document_id = UNSET
        else:
            occupancy_document_id = UUID(_occupancy_document_id)




        service_ref = d.pop("serviceRef", UNSET)

        def _parse_customer_authority_date(data: object) -> datetime.date | datetime.datetime | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                customer_authority_date_type_0 = datetime.date.fromisoformat(data)



                return customer_authority_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, str):
                raise TypeError()
            customer_authority_date_type_1 = datetime.datetime.fromisoformat(data)



            return customer_authority_date_type_1

        customer_authority_date = _parse_customer_authority_date(d.pop("customerAuthorityDate", UNSET))


        pots_interconnect = d.pop("potsInterconnect", UNSET)

        _installation_workforce = d.pop("installationWorkforce", UNSET)
        installation_workforce: PostProductOrdersNcasBodyInstallationWorkforce | Unset
        if isinstance(_installation_workforce,  Unset):
            installation_workforce = UNSET
        else:
            installation_workforce = check_post_product_orders_ncas_body_installation_workforce(_installation_workforce)




        install_option_central_splitter = d.pop("installOptionCentralSplitter", UNSET)

        _vlan_mode = d.pop("vlanMode", UNSET)
        vlan_mode: PostProductOrdersNcasBodyVlanMode | Unset
        if isinstance(_vlan_mode,  Unset):
            vlan_mode = UNSET
        else:
            vlan_mode = check_post_product_orders_ncas_body_vlan_mode(_vlan_mode)




        uni_vlan_id = d.pop("uniVlanId", UNSET)

        post_product_orders_ncas_body = cls(
            loc_id=loc_id,
            bandwidth_product_sku=bandwidth_product_sku,
            order_reference=order_reference,
            copper_pair_id=copper_pair_id,
            informed_consent=informed_consent,
            restoration_sla_sku=restoration_sla_sku,
            end_user_ref=end_user_ref,
            priority_assist=priority_assist,
            end_user=end_user,
            appointment_id=appointment_id,
            transfer_type=transfer_type,
            occupancy_document_id=occupancy_document_id,
            service_ref=service_ref,
            customer_authority_date=customer_authority_date,
            pots_interconnect=pots_interconnect,
            installation_workforce=installation_workforce,
            install_option_central_splitter=install_option_central_splitter,
            vlan_mode=vlan_mode,
            uni_vlan_id=uni_vlan_id,
        )


        post_product_orders_ncas_body.additional_properties = d
        return post_product_orders_ncas_body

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
