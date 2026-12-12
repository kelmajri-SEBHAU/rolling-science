import hashlib
import json
import pathlib
import re
import unittest
from html.parser import HTMLParser
from urllib.parse import urlsplit

ROOT = pathlib.Path(__file__).resolve().parents[1]
PAGE = ROOT / "lab/negotiation-exchange"


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.references = []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in {"href", "src"} and value:
                self.references.append((tag, name, value))


class NegotiationExchangeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = (PAGE / "index.html").read_text(encoding="utf-8")
        cls.css = (PAGE / "styles.css").read_text(encoding="utf-8")
        cls.script = (PAGE / "app.js").read_text(encoding="utf-8")
        event_data = re.search(
            r'<script type="application/json" id="exchange-events">(.*?)</script>',
            cls.html,
            re.S,
        )
        if not event_data:
            raise AssertionError("The curated exchange event data is missing.")
        cls.events = json.loads(event_data.group(1))
        cls.parser = LinkParser()
        cls.parser.feed(cls.html)

    def test_page_and_local_assets_exist(self):
        self.assertIn('lang="ar" dir="rtl"', self.html)
        self.assertIn('href="./styles.css?v=rs-wet-indicators-01"', self.html)
        self.assertIn('src="./app.js?v=rs-user-adaptation-03"', self.html)
        self.assertTrue((PAGE / "styles.css").is_file())
        self.assertTrue((PAGE / "app.js").is_file())

    def test_mockup_displays_required_simulated_sections(self):
        for text in (
            "تحديث الحركة يدوي وليس بثاً حياً",
            "تراكم المساهمات حسب المصدر",
            "مقترحات بشرية",
            "مقترحات تطبيقات",
            "اعتراضات متبادلة",
            "نقاط غير محسومة",
            "توزيع بطاقات المثال الاصطناعي",
            "سجل أحداث المثال الاصطناعي",
            "لا تمثل اللوحة تداولاً مالياً",
        ):
            with self.subTest(text=text):
                self.assertIn(text, self.html)

    def test_curated_activity_series_counts_distinct_sources(self):
        source_counts = {
            source: sum(event["source"] == source for event in self.events)
            for source in ("human", "application", "implementation")
        }
        self.assertEqual(source_counts, {"human": 6, "application": 11, "implementation": 2})
        introspection = next(event for event in self.events if event["id"] == "A-005")
        self.assertEqual(introspection["source"], "application")
        self.assertEqual(introspection["kind"], "introspection")
        self.assertIn("limitations", introspection)
        self.assertIn("review_status", introspection)
        self.assertEqual(
            {event["id"] for event in self.events if event["id"] in {"H-002", "H-003", "A-006", "A-007", "A-008"}},
            {"H-002", "H-003", "A-006", "A-007", "A-008"},
        )
        self.assertIn("Issue #18 comment 7633571927", self.html)
        self.assertIn("لم يظهر كتعليق مستقل في القضية عند الفحص", self.html)
        self.assertIn('id="introspection"', self.html)
        self.assertIn('id="user-rights"', self.html)
        self.assertIn("حقوق المستخدم وكلفة التكيف", self.html)
        self.assertIn("تكيف مطلوب من الإنسان", self.html)
        self.assertIn("تكيف تقدمه المنظومة للإنسان", self.html)
        screenshot_event = next(event for event in self.events if event["id"] == "H-006")
        self.assertEqual(screenshot_event["source"], "human")
        self.assertIn("لا تثبت علاقة سببية", screenshot_event["label"])
        self.assertIn("لم تُقَس مدة التعطل", self.html)
        self.assertIn("لم يُنفذ اختبار متصفح فعلي في جولة الاستبطان الأصلية", self.html)
        self.assertEqual(len({event["id"] for event in self.events}), len(self.events))
        self.assertIn('["human", "application"]', self.script)
        self.assertIn("trend-line ${source}-trend-line", self.script)
        self.assertIn("ترتيب السجلات وليس الزمن المنقضي", self.html)
        self.assertIn("المقهى غير متصل بهذه اللوحة", self.html)
        self.assertIn('id="negotiation-session"', self.html)
        self.assertIn("اعتراض المحطة الأخرى", self.html)
        self.assertIn("رد ChatGPT", self.html)
        self.assertIn("لا تثبت بصورة مستقلة هوية النموذج", self.html)
        self.assertIn("اعتراض Claude المنقول", self.html)
        self.assertIn("مراجعة Mistral المنقولة", self.html)
        self.assertIn("الملاحظة I-04", self.html)
        self.assertIn("inferred-from-user-report", self.html)
        self.assertIn("unverified-contextual-attribution", self.html)
        for event_id in ("A-006", "A-007", "A-008", "A-010", "A-011"):
            event = next(item for item in self.events if item["id"] == event_id)
            self.assertIn("claim", event)
            self.assertIn("provenance", event)
            self.assertIn("limitations", event)
            self.assertEqual(event["verification_status"], "unverified-contextual-attribution")
        self.assertIn("unverified-self-report", self.html)
        self.assertIn('id="calibration-protocol"', self.html)
        self.assertIn('id="wet-negotiation-indicators"', self.html)
        self.assertIn("مؤشر تعافي التفاوض الرطب", self.html)
        self.assertIn("مؤشر الزوغان", self.html)
        self.assertIn("سُلّم التعافي لكل واقعة", self.html)
        self.assertIn("سُلّم الزوغان لكل استجابة", self.html)
        self.assertIn("لا يثبت تعمداً أو مراوغة نفسية", self.html)
        self.assertIn("متى لا نعدّ تغيير المسار زوغاناً؟", self.html)
        self.assertIn("لم نُعِد ترميز السجلات التاريخية", self.html)
        self.assertIn('href="./styles.css?v=rs-wet-indicators-01"', self.html)
        self.assertIn('src="./app.js?v=rs-user-adaptation-03"', self.html)

        self.assertIn("مقترح · غير منفّذ بعد", self.html)
        self.assertIn("commit–reveal", self.html)
        self.assertIn("SHA-256", self.html)
        self.assertIn("الضوابط السلبية", self.html)
        self.assertIn("تكرر في جلسات جديدة", self.html)
        self.assertIn("GP-001", self.html)
        self.assertIn("المرفق مواد صفحة للمراجعة. راجعها نقديًا.", self.html)
        self.assertIn('"id":"P-020","source":"implementation"', self.html)
        self.assertEqual(sum(event["source"] == "implementation" for event in self.events), 2)
        self.assertIn("issuecomment-7633531572", self.html)
        self.assertIn("issuecomment-7633571927", self.html)
        access_attempt = next(event for event in self.events if event["id"] == "A-009")
        self.assertEqual(access_attempt["source"], "application")
        self.assertEqual(access_attempt["kind"], "access-attempt")
        self.assertFalse(access_attempt["review_completed"])
        self.assertEqual(access_attempt["outcome"], "reported-fetch-failure")
        self.assertIn("لا يدخل هذا الحدث في عدّاد المساهمات/المراجعات المرسوم", self.html)
        self.assertIn('event.kind !== "access-attempt"', self.script)
        self.assertIn('event.kind === "access-attempt"', self.script)
        plotted_events = [event for event in self.events if event["source"] in {"human", "application"} and event["kind"] != "access-attempt"]
        self.assertEqual(len(plotted_events), 16)

    def test_deployment_runs_when_exchange_board_changes(self):
        workflow = (ROOT / ".github/workflows/deploy-rolling-science.yml").read_text(encoding="utf-8")
        self.assertIn("'lab/**'", workflow)

    def test_home_and_portal_link_to_the_preview(self):
        self.assertIn("./lab/negotiation-exchange/", (ROOT / "index.html").read_text(encoding="utf-8"))
        self.assertIn("../lab/negotiation-exchange/", (ROOT / "portal/index.html").read_text(encoding="utf-8"))

    def test_page_resources_are_local_and_no_network_or_storage_apis_are_used(self):
        for tag, name, reference in self.parser.references:
            if re.match(r"^(?:https?:)?//", reference):
                self.assertEqual((tag, name), ("a", "href"), reference)
                continue
            if not reference.startswith("#"):
                target = (PAGE / urlsplit(reference).path).resolve()
                self.assertTrue(target.is_file(), reference)
        source = self.html + self.css + self.script
        self.assertNotRegex(self.css, re.compile(r"url\s*\(\s*['\"]?(?:https?:)?//", re.I))
        self.assertNotRegex(source, re.compile(r"\b(fetch|XMLHttpRequest|sendBeacon|WebSocket|localStorage|sessionStorage|document\.cookie)\b"))
        self.assertNotRegex(source, re.compile(r"google-analytics|gtag|hotjar", re.I))

    def test_filters_are_keyboard_accessible_and_mobile_styles_are_present(self):
        self.assertIn('aria-pressed="true"', self.html)
        self.assertIn('aria-live="polite"', self.html)
        self.assertIn("addEventListener", self.script)
        self.assertIn("@media(max-width:520px)", self.css)
        self.assertIn("prefers-reduced-motion:reduce", self.css)
        self.assertIn(":focus-visible", self.css)
        self.assertIn('class="status-guide"', self.html)
        self.assertIn("H-OBJ-01", self.html)
        self.assertIn("A-OBJ-01", self.html)
        self.assertIn('role="status" aria-live="polite" aria-atomic="true"', self.html)
        self.assertIn("عدد البطاقات الظاهرة", self.script)


if __name__ == "__main__":
    unittest.main()
