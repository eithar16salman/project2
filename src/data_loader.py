import os

import pandas as pd


def get_project_root():
    """Return the root directory of the project."""

    return os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )


def load_data(filename):
    """Load a CSV dataset from the project's data folder."""

    path = os.path.join(
        get_project_root(),
        "data",
        filename
    )

    try:
        df = pd.read_csv(
            path,
            encoding="utf-8"
        )

    except FileNotFoundError:
        print("Error: could not find the file at", path)
        return None

    except pd.errors.EmptyDataError:
        print("Error: the file is empty.")
        return None

    except UnicodeDecodeError:
        try:
            df = pd.read_csv(
                path,
                encoding="latin1"
            )
        except Exception as error:
            print("Error: could not read the file.")
            print("Details:", error)
            return None

    except pd.errors.ParserError:
        print("Error: could not parse the CSV file.")
        return None

    except OSError as error:
        print("Error: could not access the file.")
        print("Details:", error)
        return None

    return df

