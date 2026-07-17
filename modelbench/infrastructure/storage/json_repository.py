"""JSON repository implementation for saving run results and summaries."""
import os
import json
from datetime import datetime
from pathlib import Path
from typing import Dict


class JsonRepository:
    def __init__(self, base_path: str):
        """
        Initialize the JSON repository.

        Parameters
        ----------
        base_path: str
            Base directory where run folders and files will be stored.
        """
        self.base_path = base_path

    def _ensure_run_folder(self, run_id: str) -> str:
        """
        Ensure a folder exists for the given run_id under the base path.

        Parameters
        ----------
        run_id: str
            Identifier for the run; used as a folder name.

        Returns
        -------
        str
            Full path to the created run folder.
        """
        run_folder = os.path.join(self.base_path, run_id)
        os.makedirs(run_folder, exist_ok=True)
        return run_folder

    def save_run_result(self, run_id: str, result: Dict) -> str:
        """
        Save run result to a timestamped JSON file within the run's folder.

        Parameters
        ----------
        run_id: str
            Identifier for the run; used to create a dedicated folder.
        result: Dict
            Dictionary containing the run results to be saved.

        Returns
        -------
        str
            Path to the saved result file.
        """
        run_folder = self._ensure_run_folder(run_id)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"result_{timestamp}.json"
        file_path = os.path.join(run_folder, filename)

        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2)

        return file_path

    def save_run_summary(self, run_id: str, summary: Dict) -> str:
        """
        Save run summary to a timestamped JSON file within the run's folder.

        Parameters
        ----------
        run_id: str
            Identifier for the run; used to create a dedicated folder.
        summary: Dict
            Dictionary containing the run summary to be saved.

        Returns
        -------
        str
            Path to the saved summary file.
        """
        run_folder = self._ensure_run_folder(run_id)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"summary_{timestamp}.json"
        file_path = os.path.join(run_folder, filename)

        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(summary, f, indent=2)

        return file_path
