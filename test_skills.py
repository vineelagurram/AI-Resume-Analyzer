import unittest
from skills import extract_skills


class TestSkillExtraction(unittest.TestCase):

    def test_basic_skills(self):
        result = extract_skills("Python, SQL and Power BI")
        self.assertEqual(
            result, {"Python", "SQL", "Power BI"}
        )

    def test_case_insensitivity(self):
        result = extract_skills("PYTHON and TABLEAU")
        self.assertEqual(result, {"Python", "Tableau"})

    def test_empty_text(self):
        self.assertEqual(extract_skills(""), set())

    def test_genai_skills(self):
        result = extract_skills("GenAI and RAG with LLMs")
        self.assertEqual(
            result, {"Generative AI", "RAG", "LLMs"}
        )


if __name__ == "__main__":
    unittest.main()