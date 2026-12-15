import unittest

from flujo_demo import SYNTHETIC_IMAGE, analyze, valid_response


RESULT = {"decision": "review", "summary": "Imagen de prueba"}


class ImageTaskTest(unittest.TestCase):
    def test_success_does_not_call_fallback(self):
        def primary(image):
            self.assertEqual(image, SYNTHETIC_IMAGE)
            return RESULT

        def unused(_image):
            self.fail("No corresponde otro intento")

        result = analyze(SYNTHETIC_IMAGE, ("primary", primary), ("fallback", unused))
        self.assertEqual(result["status"], "validated")
        self.assertEqual(result["response"], RESULT)
        self.assertEqual(result["attempts"], [{"provider": "primary", "result": "accepted"}])

    def test_invalid_response_uses_fallback(self):
        result = analyze(
            SYNTHETIC_IMAGE,
            ("primary", lambda _: {"unexpected": "output"}),
            ("fallback", lambda _: RESULT),
        )
        self.assertEqual(result["status"], "validated")
        self.assertEqual([item["result"] for item in result["attempts"]], ["invalid_response", "accepted"])

    def test_timeout_uses_fallback(self):
        def timed_out(_image):
            raise TimeoutError

        result = analyze(SYNTHETIC_IMAGE, ("primary", timed_out), ("fallback", lambda _: RESULT))
        self.assertEqual([item["result"] for item in result["attempts"]], ["timeout", "accepted"])

    def test_two_errors_leave_the_decision_for_human_review(self):
        calls = []

        def invalid(_image):
            calls.append("call")
            return None

        result = analyze(SYNTHETIC_IMAGE, ("primary", invalid), ("fallback", invalid))
        self.assertEqual(result["status"], "manual_review")
        self.assertIsNone(result["response"])
        self.assertEqual(len(calls), 2)

    def test_schema_rejects_extra_fields_bad_decisions_and_invalid_summaries(self):
        responses = (
            {**RESULT, "extra": "unexpected"}, {**RESULT, "decision": []},
            {**RESULT, "decision": "act"}, {**RESULT, "summary": " "},
            {**RESULT, "summary": "a" * 161}, {**RESULT, "summary": "a\nb"},
        )
        for response in responses:
            with self.subTest(response=response):
                self.assertFalse(valid_response(response))
