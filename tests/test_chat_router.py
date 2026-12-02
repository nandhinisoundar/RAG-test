import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient
from langchain_core.documents import Document
from langchain_core.messages import AIMessage

with patch.dict("os.environ", {"OPENAI_API_KEY": "test-key"}):
    from src.api.api import app
    from src.retriever.retriever import get_relevant_docs


class RetrieverTests(unittest.TestCase):
    @patch("src.retriever.retriever.Path.is_dir", return_value=True)
    @patch("src.retriever.retriever.OpenAIEmbeddings")
    @patch("src.retriever.retriever.Chroma")
    def test_queries_existing_collection(self, chroma, embeddings, _is_dir):
        documents = [Document(page_content="Example")]
        retriever = chroma.return_value.as_retriever.return_value
        retriever.invoke.return_value = documents

        self.assertEqual(get_relevant_docs("Question?"), documents)
        self.assertFalse(chroma.call_args.kwargs["create_collection_if_not_exists"])
        self.assertIs(chroma.call_args.kwargs["embedding_function"], embeddings.return_value)
        retriever.invoke.assert_called_once_with("Question?")

    @patch("src.retriever.retriever.Path.is_dir", return_value=False)
    def test_missing_database_is_reported(self, _is_dir):
        with self.assertRaises(FileNotFoundError):
            get_relevant_docs("Question?")


class ChatRouterTests(unittest.TestCase):
    @patch("src.api.chat_router.llm")
    @patch("src.api.chat_router.get_relevant_docs")
    def test_answer_uses_retrieved_context(self, get_docs, llm):
        get_docs.return_value = [
            Document(page_content="First passage"),
            Document(page_content="Second passage"),
        ]
        llm.invoke.return_value = AIMessage(content="An answer")

        with TestClient(app) as client:
            response = client.post("/ask", json={"question": "What happened?"})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"answer": "An answer"})
        get_docs.assert_called_once_with("What happened?")
        prompt = llm.invoke.call_args.args[0]
        self.assertIn("First passage\n\nSecond passage", prompt)
        self.assertIn("What happened?", prompt)


if __name__ == "__main__":
    unittest.main()
