from dataclasses import dataclass
from pathlib import Path
import os

@dataclass
class Src_Path:
    SRC_DATA_PATH =  Path("C:/Users/habee/Documents/Haseeb/Airbnb/raw_data")
    DB_PATH = Path("Airbnb.db")