import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
PORTAL = ROOT / 'portal'
PAGES = {'alnatiq': 'alnatiq-research.html', 'harm': 'harm-research.html', 'meaning': 'meaning-research.html', 'flow': 'flow-research.html'}
NOTICE = 'هذه صفحة تجريبية غرضها عرض محتويات المشروع ونتائج التفاوض في وسيلة متعددة الوسائط، للمساعدة على إثراء التفاوض الرطب بصورة معلنة وصريحة وشفافة.'

class ResearchPageStructureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.home = (PORTAL / 'index.html').read_text(encoding='utf-8')
        cls.script = (PORTAL / 'research-pages.js').read_text(encoding='utf-8')
        cls.style = (PORTAL / 'research-pages.css').read_text(encoding='utf-8')

    def test_all_four_pages_exist_and_are_linked_from_home(self):
        for filename in PAGES.values():
            with self.subTest(page=filename):
                self.assertTrue((PORTAL / filename).is_file())
                self.assertIn(filename, self.home)

    def test_each_page_declares_page_key_and_shared_assets(self):
        for key, filename in PAGES.items():
            with self.subTest(page=filename):
                html = (PORTAL / filename).read_text(encoding='utf-8')
                self.assertIn('data-page="' + key + '"', html)
                self.assertIn('href="./research-pages.css"', html)
                self.assertIn('src="./research-pages.js"', html)
                self.assertIn('id="notice-text"', html)

    def test_required_notice_is_rendered_by_shared_script(self):
        self.assertIn(NOTICE, self.script)
        self.assertIn('$("notice-text").textContent=notice', self.script)
        self.assertIn('ولا يعني ظهوره اعتماده علمياً أو إقرار GP-001 بتنفيذه', self.script)

    def test_evidence_statuses_and_sources_are_present(self):
        for status in ('DOCUMENTED', 'PROPOSED', 'RESEARCH QUESTION', 'NOT IMPLEMENTED'):
            self.assertIn(status, self.script)
        self.assertIn('evidence-list', self.script)

    def test_contributions_are_local_and_not_automatically_submitted(self):
        self.assertIn('localStorage.setItem(key,JSON.stringify(records))', self.script)
        self.assertIn('LOCAL_DRAFT_NOT_SUBMITTED', self.script)
        self.assertIn('لم تُرسل ولم تُراجع ولم تُعتمد', self.script)
        self.assertNotIn('fetch(', self.script)
        self.assertNotIn('GenUI', self.script)

    def test_audio_is_synthetic_and_no_microphone_capture_exists(self):
        self.assertIn('AudioContext', self.script)
        self.assertIn('تشغيل نغمة اصطناعية ثابتة 440 Hz', self.script)
        self.assertNotIn('getUserMedia', self.script)
        self.assertNotIn('MediaRecorder', self.script)

    def test_mobile_and_reduced_motion_styles_exist(self):
        self.assertIn('@media(max-width:560px)', self.style)
        self.assertIn('prefers-reduced-motion:reduce', self.style)

if __name__ == '__main__':
    unittest.main()
