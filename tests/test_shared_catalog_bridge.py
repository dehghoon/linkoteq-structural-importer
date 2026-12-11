"""Run with Core packages/python and Importer src on PYTHONPATH."""
import hashlib
import unittest
from linkoteq_importer.shared_catalog_bridge import read_core_catalog, require_approved_catalog
from linkoteq_shared_catalog import CatalogIntegrityError

C = 'a'*40
D = b'{"materials":[{"id":"M-1"}]}'

def manifest(status='reference-only'):
    return dict(schema_revision=1,core_commit=C,catalog_id='materials',catalog_version='test',record_key='materials',record_count=1,payload_sha256=hashlib.sha256(D).hexdigest(),status=status)

class BridgeTests(unittest.TestCase):
    def test_read(self):
        result=read_core_catalog(D,manifest(),approved_core_commit=C,approved_catalog_id='materials')
        self.assertEqual(result.records[0]['id'],'M-1')
    def test_not_auto_approved(self):
        result=read_core_catalog(D,manifest(),approved_core_commit=C,approved_catalog_id='materials')
        with self.assertRaises(CatalogIntegrityError):require_approved_catalog(result)
    def test_pinned_id(self):
        with self.assertRaises(CatalogIntegrityError):read_core_catalog(D,manifest(),approved_core_commit=C,approved_catalog_id='other')
