"""Protect the generated SDK model names when single and bulk writes share schemas."""

import json
from pathlib import Path
import runpy
import unittest

ROOT = Path(__file__).resolve().parent.parent
preserve_seller_media_names = runpy.run_path(
    str(ROOT / "scripts" / "seller_media_generator_contract.py")
)["preserve_seller_media_names"]


class SellerMediaGeneratorContractTest(unittest.TestCase):
    def test_existing_request_models_are_shared_with_bulk_writes(self):
        contract = json.loads((ROOT / "openapi.json").read_text(encoding="utf-8"))
        preserve_seller_media_names(contract)

        ref = "#/components/schemas/"
        operations = contract["paths"]
        edit = operations["/api/v1/seller/medias/{id}"]["patch"]
        self.assertEqual(
            edit["requestBody"]["content"]["application/json"]["schema"]["$ref"],
            ref + "UpdateSellerMediaRequest",
        )
        schemas = contract["components"]["schemas"]
        bulk = schemas["BulkSellerMediaUpdateItem"]["properties"]
        create = schemas["CreateSellerMediaRequest"]["properties"]
        single = schemas["UpdateSellerMediaRequest"]["properties"]
        self.assertEqual(bulk["postOffer"], single["postOffer"])
        self.assertEqual(bulk["linkAdditionOffer"], create["linkAdditionOffer"])
        self.assertEqual(bulk["linkAdditionOffer"]["$ref"], ref + "UpdateSellerMediaRequestLinkAdditionOffer")
        self.assertEqual(
            create["postOffer"]["properties"]["pricingOptions"]["items"]["$ref"],
            ref + "UpdateSellerMediaRequestPostOfferPricingOptionsInner",
        )
        self.assertEqual(bulk["extraServices"]["items"]["$ref"], ref + "UpdateSellerMediaRequestExtraServicesInner")
        self.assertTrue(schemas["UpdateSellerMediaRequestLinkAdditionOffer"]["nullable"])
