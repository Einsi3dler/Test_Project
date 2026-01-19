import subprocess
from io import StringIO
from pathlib import Path
from typing import Optional

import pandas as pd


class RStatsRunner:
    def __init__(self, rscript_path: Optional[str] = None):
        """
        Initialize the RStatsRunner.

        Parameters
        ----------
        rscript_path : str, optional
            Path to the Rscript executable (default: "Rscript")
        """
        self.rscript_path = rscript_path or "Rscript"

    def compute_cv_matrix(self, feature_table: pd.DataFrame) -> pd.DataFrame:
        """
        Compute per-feature coefficient of variation using R.

        Parameters
        ----------
        feature_table : pd.DataFrame
            Rows = features, columns = samples

        Returns
        -------
        pd.DataFrame
            DataFrame with one column 'CV'
        """
        # Locate the R script
        r_script = Path(__file__).resolve().parent.parent / "r" / "cv_calc.R"

        if not r_script.exists():
            raise FileNotFoundError(f"R script not found: {r_script}")

        # Convert DataFrame to CSV (in memory)
        buffer = StringIO()
        feature_table.to_csv(buffer)
        csv_input = buffer.getvalue()

        # Run R script
        process = subprocess.run(
            [self.rscript_path, str(r_script)],
            input=csv_input,
            text=True,
            capture_output=True,
            check=True,
        )

        # Convert R output back to DataFrame
        result = pd.read_csv(StringIO(process.stdout), index_col=0)
        return result

