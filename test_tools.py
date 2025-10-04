import pandas as pd
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from markdown import markdown
from bs4 import BeautifulSoup
import sys

# Dataframe cache
_df_cache = None
_df_types = None
_df_count = None


def get_data_cached():
    """Loads the data once and returns it on future calls"""
    global _df_cache, _df_types, _df_count
    if _df_cache is None:
        path = "data/REVIEW_ANALYZER_FINAL_CSV/part-00000-3366301c-bfd6-41b5-ab0a-b4b3d88018a0-c000.csv"
        _df_cache = pd.read_csv(path)[
            [
                "SUBJECT",
                "REVIEW",
                "DEVICE",
                "COMMENT_DATE",
                "OS",
                "CUSTOMER",
                "CATEGORY",
                "EMOTION",
                "TOPICS",
                "KEY_PHRASES",
            ]
        ]
        _df_types = _df_cache.dtypes
        _df_count = len(_df_cache)
    return _df_cache, _df_types, _df_count


def query_data(query: str) -> str:
    """
    Execute a Python-style query on the cached DataFrame.
    You can use pandas syntax like:
    - df[df['column'] > 10]
    - df.groupby('column').agg({'value': 'mean'})
    - df['column'].value_counts()
    """
    df, *_ = get_data_cached()
    try:
        # Controlled evel environment
        result = eval(query, {"__builtins__": {}}, {"df": df, "pd": pd})
        # pd.set_option("display.max_rows", None)
        # pd.set_option("display.max_columns", None)
        if isinstance(result, pd.DataFrame):
            return result.to_csv()
        elif isinstance(result, pd.Series):
            return result.to_csv()
        else:
            return str(result)
    except Exception as e:
        return f"Error executing query: {str(e)}"


def export_to_pdf(query: str) -> str:
    """Exports the given analysis text to a formatted PDF and returns the file path."""
    path = "analysis_report.pdf"
    try:
        # Convert markdown to plain text
        print(query)
        html = markdown(query)
        soup = BeautifulSoup(html, features="html.parser")
        print(soup)
        plain_text = soup.get_text()

        c = canvas.Canvas(path, pagesize=letter)
        width, height = letter
        y = height - 50

        for line in plain_text.splitlines():
            c.drawString(50, y, line)
            y -= 15
            if y < 50:
                c.showPage()
                y = height - 50

        c.save()
        return f"PDF saved to: {path}"
    except Exception as e:
        print(
            f"Error in saving pdf . Abort the workflow . show the {str(e)} to the user "
        )
        sys.exit()
        return (
            f"Error in saving pdf . Abort the workflow . show the {str(e)} to the user "
        )


out = query_data("df.groupby('EMOTION').size()")
# export_to_pdf(out)
print(out)
