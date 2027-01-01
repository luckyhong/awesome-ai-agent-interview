import unittest
from test_d21 import WebCase


class D22Tests(WebCase):
    def test_assets_and_security_headers(self):
        r=self.api("/",token=None)
        self.assertEqual(r.status_code,200)
        self.assertIn('id="approve"',r.text)
        self.assertIn('id="receipt"',r.text)
        self.assertIn("frame-ancestors 'none'",r.headers["content-security-policy"])
        self.assertEqual(r.headers["cache-control"],"no-store")
        js=self.api("/app.js",token=None)
        self.assertIn("textContent",js.text)
        self.assertNotIn("innerHTML",js.text)
        self.assertNotIn("localStorage",js.text)
        self.assertEqual(self.api("/style.css",token=None).status_code,200)

    def test_explicit_cancel_rejects_later_commit(self):
        f=self.preview()
        self.assertEqual(self.api("/api/decision",{**f,"decision":"cancel"}).status_code,200)
        self.assertEqual(self.api("/api/decision",{**f,"decision":"approve"}).status_code,409)
        self.assertEqual(self.counts(),(1,0,0))
