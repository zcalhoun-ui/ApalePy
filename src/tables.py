import pandas as pd
import re
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from pathlib import Path
from stats import Stats
from shared_styles import title_case, make_dir

class Tables:
    """ Builds and exports APA 7th-edition formatted tables to Word (.docx)
    
    Wraps a pandas DataFrame with Stats to generate formatted summary 
    and participant characteristic tables with sequential numbering, APA borders,
    and italicized statistical markers. Tables can be exported on new or existing, 
    separate documents or in the same document.
    
    Parameters
    ----------
    dataframe: pd.DataFrame
        Input dataset used to compute statistical summaries
    title: str, optional
        Default title applied to exported tables. Default: ``"Title"''
    note: str, optional
            Default note displayed below exported tables. Default: ``"Note: NA"'' 
    dropNA : bool, optional
        If True, drops rows containing NaN values during column validation.
        If False, raises a ValueError when NaNs are present. Default: False.
    output_dir : Path or None, optional
        Directory where exported ``.docx`` files are saved. If None, defaults
        to ``~/Documents/ApalePy_exports``. 

    Examples
    --------
    >>> import pandas as pd
    >>> from tables import Tables
    >>> df = pd.read_csv("donner.csv")
    >>> tbl = Tables(df, dropNA=True)

    Generate and export an APA summary table:

    >>> summary = tbl.apa_summary("age", "age2")
    >>> tbl.to_docx(summary, filename="donner_report.docx", title="Descriptive Statistics")
     
    """
    def __init__(self, dataframe, title = "Title", note = "Note: NA", dropNA: bool = False, output_dir: Path | None = None,):
        self.table_count = 0
        self.title = title
        self.note = note
        self.dataframe = dataframe
        self.stats = Stats(dataframe, dropNA=dropNA)
        self.output_dir = (
            Path(output_dir)
            if output_dir is not None
            else Path.home()/ "Documents" / "ApalePy_exports"
        )

    def apa_summary(self, *columns: str, decimals: int = 2) -> pd.DataFrame:
        '''builds summary table for numerical variables
        Parameters: columns (user provided names of DataFrame columns, 
        demicals: int deciding the number of decimals numbers are reported as, default 2
        returns dataframe with mean, median, stdev, minmax tuple of each column
        raises: ValueError if no columns are provided, or if NAN values are present while `dropNA=False`
               KeyError if one or more column names are not found in self.dataframe
               TypeError if any selected column is non-numeric'''
        # rename variable names using styling function here
        mean_dict = self.stats.mean(*columns)
        medians_dict = self.stats.median(*columns)
        sd_dict = self.stats.stdev(*columns)
        minmax_dict = self.stats.minmax(*columns)
        summary_df = pd.DataFrame(
            [
                (
                    col.replace("_", " ").title(),
                    f"{mean_dict[col]:.{decimals}f} ({sd_dict[col]:.{decimals}f})",
                    f"{medians_dict[col]:.{decimals}f} [{minmax_dict[col][0]:.{decimals}f}, {minmax_dict[col][1]:.{decimals}f}]",
                )
                for col in columns
            ],
            columns=["Variable", "M (SD)", "Mdn [Min, Max]"],
        )
        return summary_df

    def apa_participants(self, *columns: str) -> pd.DataFrame:
         '''builds summary table for categorical participant characteristics 
         wrapping Stats cat_prorp()
         Parameters: columns provided by user (str names of DataFrame columns
         Returns: DataFrame with the number and proportion of each) for each column provided
         Raises: ValueError if no columns are provided, or if NAN values are present while `dropNA=False`
         KeyError if one or more column names are not found in self.dataframe
         '''
         cat_prorp_dict = self.stats.cat_prorp(*columns)
         rows = []

         for col in columns:
            counts = cat_prorp_dict[col]["Count"]
            pcts = cat_prorp_dict[col]["Percentage"]

            # Variable header row
            rows.append((col.replace("_", " ").title(), "", ""))

            # Sub-rows indented by 3 spaces ("   ")
            for category, count in counts.items():
                pct = pcts[category]
                rows.append((f"   {category}", count, f"{pct:.1f}%"))

         summary_df = pd.DataFrame(rows, columns=["Characteristic", "n", "%"])
         return summary_df
         


    def to_docx(self, summary_df: pd.DataFrame, filename: str = "summary_table.docx", output_dir: str | Path | None = None,
                 table_number: int| None = None, title: str = "Descriptive Statistics", note: str | None = None, append: bool = True) -> None:
        """Method to write a DataFrame into a formatted Word (.docx) table following APA7th guidlines.
        Calls various helper methods to meet different formatting standards
        Parameters:
        summary_df: existing dataframe already formatted into  """
        target_dir = Path(output_dir) if output_dir is not None else self.output_dir
        file_path = make_dir(filename=filename, target_dir=target_dir, extension=".docx")

        if append and file_path.exists():
            doc = Document(file_path)      
        else:
            doc = Document()
            self.table_count = 0
        current_table_num = self._track_tables(table_number)

        style = doc.styles["Normal"]
        style.font.name = "Times New Roman"
        style.font.size = Pt(12)

        num_p = doc.add_paragraph()
        num_p.paragraph_format.space_after = Pt(6)
        num_run = num_p.add_run(f"Table {current_table_num}")
        num_run.bold = True

        title = title_case(title)
        title_p = doc.add_paragraph()
        title_p.paragraph_format.space_after = Pt(6)
        title_run = title_p.add_run(title)
        title_run.italic = True

        table = doc.add_table(rows=1, cols=len(summary_df.columns))
        self._set_column_widths_and_padding(table, len(summary_df.columns))
        self._set_apa_borders(table)

        # Write header row
        header_cells = table.rows[0].cells
        for col_idx, col_name in enumerate(summary_df.columns):
            cell = header_cells[col_idx]
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if col_idx == 0 else WD_ALIGN_PARAGRAPH.CENTER
            self._format_apa_header(p, str(col_name))

        # Write data rows
        for row in df.itertuples(index=False):
            row_cells = table.add_row().cells
            for col_idx, value in enumerate(row):
                row_cells[col_idx].text = str(value)
        
        if note:
            note_p = doc.add_paragraph()
            note_p.paragraph_format.space_before = Pt(6)
            note_label = note_p.add_run("Note. ")
            note_label.italic = True
            note_p.add_run(note)

        doc.save(file_path)
        print(f"Your file {file_path.name} has successfully been generated and can be found at {file_path}")
        return file_path
    
    def _track_tables(self, table_number: int | None = None):
            """Helper function called by to_docx which tracks the number of tables produced"""
            if table_number is not None:
                self.table_count = table_number
            else:
                self.table_count += 1
            return self.table_count
    
    def _format_apa_header(self, paragraph, header_text: str) -> None:
                    """Italicizes APA statistical abbreviations (M, SD, Mdn, Min, Max) in column headers."""
                    tokens = ["Mdn", "SD", "M", "Min", "Max", "n"]
                    # Split while preserving tokens so only statistical abbreviations are italicized
                    parts = re.split(r"\b(Mdn|SD|M|Min|Max|n)\b", header_text)
                    for part in parts:
                        if not part:
                            continue
                        run = paragraph.add_run(part)
                        if part in tokens:
                            run.italic = True

    def _set_apa_borders(self, table) -> None:
        """Sets top border, header bottom border, and table bottom border only."""
        tblPr = table._tbl.tblPr
        borders = OxmlElement("w:tblBorders")
        border_specs = {
            "top": "single",
            "bottom": "single",
            "insideH": "none",
            "left": "none",
            "right": "none",
            "insideV": "none",
        }
        for side, val in border_specs.items():
            el = OxmlElement(f"w:{side}")
            el.set(qn("w:val"), val)
            if val == "single":
                el.set(qn("w:sz"), "6")  # 0.75 pt line
                el.set(qn("w:space"), "0")
                el.set(qn("w:color"), "auto")
            borders.append(el)
        tblPr.append(borders)

        # Add bottom border specifically under the header row (row 0)
        for cell in table.rows[0].cells:
            tcPr = cell._tc.get_or_add_tcPr()
            tcBorders = OxmlElement("w:tcBorders")
            bottom = OxmlElement("w:bottom")
            bottom.set(qn("w:val"), "single")
            bottom.set(qn("w:sz"), "6")
            bottom.set(qn("w:space"), "0")
            bottom.set(qn("w:color"), "auto")
            tcBorders.append(bottom)
            tcPr.append(tcBorders)

    def _set_column_widths_and_padding(self, table, num_cols: int) -> None:
        """Sets explicit column widths and horizontal cell padding for clean APA spacing."""
        table.autofit = False

        # Give the label column more room and space out numeric columns evenly
        first_col_width = Inches(3.0)
        stat_col_width = Inches(1.25)

        for row in table.rows:
            for idx, cell in enumerate(row.cells):
                cell.width = first_col_width if idx == 0 else stat_col_width

                # Add horizontal padding (in twentieths of a point: 180 dxa = 0.125 inches)
                tcPr = cell._tc.get_or_add_tcPr()
                tcMar = OxmlElement("w:tcMar")
                for side, dxa in [("left", "180"), ("right", "180"), ("top", "60"), ("bottom", "60")]:
                    margin = OxmlElement(f"w:{side}")
                    margin.set(qn("w:w"), dxa)
                    margin.set(qn("w:type"), "dxa")
                    tcMar.append(margin)
                tcPr.append(tcMar)


donner = pd.read_csv("donner.csv")
donner["age2"] = donner["age"] * 2 
sim2 = Tables(donner, dropNA=True)

# Saves as Table 1
summary = sim2.apa_summary("age", "age2")
sim2.to_docx(summary, filename="donner_report3.docx", title="Descriptive Statistics for Donner Party", note="N = 73")

# Appends to the same file as Table 2
participants = sim2.apa_participants("sex", "status")
sim2.to_docx(participants, filename="donner_report3.docx", title="Participant Characteristics")
