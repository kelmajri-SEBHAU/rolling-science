import json
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
PORTAL = ROOT / "portal"


class VisitorPortalSmokeTests(unittest.TestCase):
    def test_required_portal_files_exist(self):
        for name in (
            "index.html",
            "styles.css",
            "app.js",
            "visitor-manifest.json",
            "README.md",
            "cafe.html",
            "ai-visitor-manifest.json",
            "station-connection-registry.json",
            "AI_STATION_ONBOARDING.md",
        ):
            with self.subTest(name=name):
                self.assertTrue((PORTAL / name).is_file())

    def test_manifest_reports_deployment_and_local_only_collection_separately(self):
        manifest = json.loads((PORTAL / "visitor-manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["portal_status"], "deployed_prototype_not_approved")
        self.assertFalse(manifest["data_collection"]["server_submission"])
        self.assertFalse(manifest["data_collection"]["local_storage"])
        self.assertFalse(manifest["data_collection"]["cookies"])
        self.assertFalse(manifest["data_collection"]["analytics"])

        deployment = manifest["deployment"]
        self.assertEqual(
            deployment["status"],
            "LATEST_ATTEMPT_SUCCEEDED_LIVE_REVISION_UNVERIFIED",
        )
        latest = deployment["latest_attempt"]
        self.assertEqual(latest["status"], "GITHUB_ACTIONS_DEPLOYMENT_SUCCEEDED")
        self.assertEqual(latest["commit_sha"], "ef19ebe4890db7fd08d70b2a5e52786ed24bcc96")
        self.assertEqual(latest["workflow_run_id"], 52135998618)
        self.assertEqual(latest["run_attempt"], 2)
        self.assertIn("not independent browser verification", latest["observed_detail"])
        last_success = deployment["last_successful"]
        self.assertEqual(last_success["commit_sha"], "ef19ebe4890db7fd08d70b2a5e52786ed24bcc96")
        self.assertEqual(last_success["workflow_run_id"], 52135998618)
        self.assertEqual(deployment["live_revision_status"], "UNVERIFIED")

    def test_aic_station_registry_is_linked_and_does_not_grant_write_access(self):
        manifest = json.loads((PORTAL / "ai-visitor-manifest.json").read_text(encoding="utf-8"))
        connection = manifest["station_connection"]
        self.assertEqual(connection["status"], "PREPARATION_ONLY")
        self.assertFalse(connection["aic_grants_repository_write"])
        self.assertTrue(connection["station_specific_authorization_required_for_code_changes"])

        registry_path = PORTAL / connection["registry"].removeprefix("./")
        registry = json.loads(registry_path.read_text(encoding="utf-8"))
        self.assertEqual(registry["registry_id"], "RS-AIC-STATION-CONNECTION-001")
        self.assertEqual(registry["status"], "PREPARATION_ONLY")
        station_ids = {station["station_id"] for station in registry["stations"]}
        self.assertEqual(
            station_ids,
            {"station-01", "station-02", "station-03", "station-04", "station-05", "station-06", "station-07", "station-08"},
        )
        for station in registry["stations"]:
            with self.subTest(station=station["station_id"]):
                self.assertIn(station["onboarding_status"], registry["station_status_values"])
                self.assertIn(station["station_connection_status"], registry["station_status_values"])
                self.assertIn(station["github_write_status"], registry["write_status_values"])
                self.assertEqual(station["github_write_status"], "NOT_GRANTED_BY_AIC")
                self.assertEqual(station["identity_status"], "WITHHELD_PENDING_INDEPENDENT_REVIEW_AND_INFORMED_CONSENT")

        cafe = (PORTAL / "cafe.html").read_text(encoding="utf-8")
        self.assertIn("station-connection-registry.json", cafe)
        self.assertIn("AI_STATION_ONBOARDING.md", cafe)
        self.assertIn('value="RS-AIC-STATION-VISIT-001"', cafe)

    def test_ai_contribution_schema_uses_canonical_repository_id(self):
        schema = json.loads((PORTAL / "ai-contribution-schema.json").read_text(encoding="utf-8"))
        self.assertEqual(
            schema["$id"],
            "https://github.com/kelmajri-SEBHAU/rolling-science/blob/main/portal/ai-contribution-schema.json",
        )

    def test_visit_schema_is_valid_json_and_supports_report_answers(self):
        schema = json.loads((ROOT / "access/ovip/VISIT_RECORD_SCHEMA.json").read_text(encoding="utf-8"))
        self.assertEqual(schema["properties"]["schema_version"]["const"], "0.1")
        introspection = schema["properties"]["introspection"]["properties"]
        self.assertIn("answers", introspection)
        self.assertTrue(introspection["answers"]["additionalProperties"] is False)
        self.assertIn("purpose", introspection["answers"]["properties"])

    def test_portal_has_no_submission_endpoint_or_browser_storage(self):
        js = (PORTAL / "app.js").read_text(encoding="utf-8")
        html = (PORTAL / "index.html").read_text(encoding="utf-8")
        self.assertNotRegex(js, re.compile(r"localStorage|sessionStorage|sendBeacon", re.I))
        self.assertNotRegex(js, re.compile(r"method\s*:\s*['\"]POST['\"]", re.I))
        self.assertNotRegex(html, re.compile(r"<form[^>]+action\s*=", re.I))
        self.assertNotRegex(html, re.compile(r"google-analytics|gtag|hotjar", re.I))

    def test_portal_downloads_json_locally(self):
        js = (PORTAL / "app.js").read_text(encoding="utf-8")
        self.assertIn("new Blob", js)
        self.assertIn("URL.createObjectURL", js)
        self.assertIn("link.download", js)


if __name__ == "__main__":
    unittest.main()
