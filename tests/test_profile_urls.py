import unittest

from hsds_profile_wizard.hsds_profile_wizard import (
    generate_schema_id_from_schema_name_url_and_version,
    get_openapi_url_from_base_url,
)


class ProfileUrlTests(unittest.TestCase):
    def test_openapi_url_preserves_profile_path(self):
        for base in ("https://example.org/local", "https://example.org/local/"):
            with self.subTest(base=base):
                self.assertEqual(
                    get_openapi_url_from_base_url(base),
                    "https://example.org/local/schema/openapi.json",
                )

    def test_schema_id_has_one_separator_before_version(self):
        for base in ("https://example.org/local", "https://example.org/local/"):
            with self.subTest(base=base):
                self.assertEqual(
                    generate_schema_id_from_schema_name_url_and_version(
                        "service.json", base, "1.0"
                    ),
                    "https://example.org/local/1.0/schema/service.json",
                )
