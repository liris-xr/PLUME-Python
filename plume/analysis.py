"""Analyses of the tables of a record."""

from __future__ import annotations

import numpy as np
import pandas as pd


def intervals(series: pd.Series) -> pd.DataFrame:
    """Returns the runs of consecutive equal values of a series indexed by
    time, e.g. the times spent in a zone or looking at each object.

    A run lasts until the time of the next value, or of the last value.

    Args:
        series: Values indexed by time. Null values end runs.

    Returns:
        Columns start, end and duration, and value for the runs of a
        non-boolean series. For a boolean series, only the runs of True.
    """
    times = series.index.to_numpy(dtype=np.float64)
    values = series.to_numpy()
    if len(values) == 0:
        columns = ["start", "end", "duration"]
        if series.dtype != bool:
            columns.append("value")
        return pd.DataFrame(columns=columns)

    is_new_run = np.ones(len(values), dtype=bool)
    is_new_run[1:] = values[1:] != values[:-1]
    starts = np.flatnonzero(is_new_run)
    ends = np.append(starts[1:], len(values) - 1)
    runs = pd.DataFrame(
        {
            "start": times[starts],
            "end": times[ends],
            "duration": times[ends] - times[starts],
            "value": values[starts],
        }
    )
    runs = runs[pd.notna(runs.value)]
    if series.dtype == bool:
        runs = runs[runs.value.astype(bool)].drop(columns="value")
    return runs.reset_index(drop=True)
