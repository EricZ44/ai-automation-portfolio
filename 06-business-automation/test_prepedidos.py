import unittest

from prepedidos import CATALOG_FIXTURE, Workflow, read_catalog


class WorkflowTest(unittest.TestCase):
    def setUp(self):
        self.workflow = Workflow(read_catalog(lambda: CATALOG_FIXTURE))
        self.workflow.create("PED", "seller-a", "DEMO-01", 2)

    def test_only_assigned_seller_or_owner_can_view(self):
        for actor, role in (("seller-a", "seller"), ("owner-a", "owner")):
            self.assertEqual(self.workflow.view("PED", actor, role)["total_cents"], 300000)
        for actor, role in (("seller-b", "seller"), ("seller-a", "guest")):
            with self.assertRaises(PermissionError):
                self.workflow.view("PED", actor, role)

    def test_seller_cannot_confirm(self):
        with self.assertRaises(PermissionError):
            self.workflow.confirm("PED", "seller-a", "seller")
        self.assertEqual(self.workflow.view("PED", "owner-a", "owner")["state"], "pending")
        self.assertEqual(len(self.workflow.audit), 1)

    def test_confirmation_does_not_duplicate_audit_entries(self):
        self.assertTrue(self.workflow.confirm("PED", "owner-a", "owner"))
        self.assertFalse(self.workflow.confirm("PED", "owner-a", "owner"))
        self.assertEqual(self.workflow.view("PED", "owner-a", "owner")["state"], "confirmed")
        self.assertEqual(len(self.workflow.audit), 2)

    def test_duplicate_catalog_entry_is_rejected(self):
        products = CATALOG_FIXTURE["products"]
        with self.assertRaises(ValueError):
            read_catalog(lambda: {"products": products + products})

    def test_invalid_quantity_does_not_create_a_preorder(self):
        with self.assertRaises(ValueError):
            self.workflow.create("OTHER", "seller-a", "DEMO-01", True)
        self.assertNotIn("OTHER", self.workflow.preorders)
