"""
File Processing Queue Status Component.
Renders an ordered list and status table for batch file ingestion.
"""

from typing import Any, Dict, List, Optional
import pandas as pd
import streamlit as st


def get_queue_status_dataframe(
    file_names: List[str],
    failed_files: Optional[Dict[str, Any]] = None,
    is_processing: bool = False,
    is_completed: bool = False,
) -> pd.DataFrame:
    """
    Build a pandas DataFrame representing the file ingestion queue order and states.

    Status states:
    - 'Failed': If the file failed extraction/OCR
    - 'Processing': If batch ingestion is actively running
    - 'Completed': If batch ingestion has successfully finished
    - 'Pending': Staged in queue, waiting for processing
    """
    if failed_files is None:
        failed_files = {}

    rows = []
    for idx, fname in enumerate(file_names, 1):
        if fname in failed_files:
            state = "Failed"
        elif is_processing:
            state = "Processing"
        elif is_completed:
            state = "Completed"
        else:
            state = "Pending"

        rows.append(
            {
                "Queue Order": idx,
                "File Name": fname,
                "Ingestion State": state,
            }
        )

    return pd.DataFrame(rows, columns=["Queue Order", "File Name", "Ingestion State"])


def render_queue_status_table(
    file_names: List[str],
    failed_files: Optional[Dict[str, Any]] = None,
    is_processing: bool = False,
    is_completed: bool = False,
) -> None:
    """Renders the queued files order status table in Streamlit UI."""
    if not file_names:
        return

    st.markdown("### 📋 File Processing Queue Order")
    df = get_queue_status_dataframe(
        file_names=file_names,
        failed_files=failed_files,
        is_processing=is_processing,
        is_completed=is_completed,
    )
    st.dataframe(df, use_container_width=True, hide_index=True)
