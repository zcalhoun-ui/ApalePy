from ApalePy.stats import Stats
from ApalePy.tables import Tables
import pandas as pd
import re
import warnings
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from pandas.api.types import is_bool_dtype, is_numeric_dtype
from ApalePy.shared_styles import title_case, make_dir
import pytest

