"""
Tests for app.components.queue_status component (#616).
"""

import pandas as pd
from unittest.mock import patch, MagicMock

from app.components.queue_status import (
    get_queue_status_dataframe,
    render_queue_status_table,
)


def test_get_queue_status_dataframe_empty():
    df = get_queue_status_dataframe([])
    assert isinstance(df, pd.DataFrame)
    assert len(df) == 0
    assert list(df.columns) == ["Queue Order", "File Name", "Ingestion State"]


def test_get_queue_status_dataframe_pending():
    files = ["doc1.pdf", "doc2.docx"]
    df = get_queue_status_dataframe(files)
    assert len(df) == 2
    assert df.loc[0, "Queue Order"] == 1
    assert df.loc[0, "File Name"] == "doc1.pdf"
    assert df.loc[0, "Ingestion State"] == "Pending"
    assert df.loc[1, "Queue Order"] == 2
    assert df.loc[1, "File Name"] == "doc2.docx"
    assert df.loc[1, "Ingestion State"] == "Pending"


def test_get_queue_status_dataframe_processing():
    files = ["file1.txt"]
    df = get_queue_status_dataframe(files, is_processing=True)
    assert df.loc[0, "Ingestion State"] == "Processing"


def test_get_queue_status_dataframe_completed():
    files = ["file1.txt"]
    df = get_queue_status_dataframe(files, is_completed=True)
    assert df.loc[0, "Ingestion State"] == "Completed"


def test_get_queue_status_dataframe_failed():
    files = ["file1.txt", "file2.pdf"]
    failed = {"file2.pdf": b"corrupted bytes"}
    df = get_queue_status_dataframe(files, failed_files=failed, is_completed=True)
    assert df.loc[0, "Ingestion State"] == "Completed"
    assert df.loc[1, "Ingestion State"] == "Failed"


@patch("streamlit.markdown")
@patch("streamlit.dataframe")
def test_render_queue_status_table(mock_dataframe, mock_markdown):
    files = ["a.pdf", "b.docx"]
    render_queue_status_table(files)
    mock_markdown.assert_called_once_with("### 📋 File Processing Queue Order")
    mock_dataframe.assert_called_once()


@patch("streamlit.markdown")
@patch("streamlit.dataframe")
def test_render_queue_status_table_empty(mock_dataframe, mock_markdown):
    render_queue_status_table([])
    mock_markdown.assert_not_called()
    mock_dataframe.assert_not_called()
