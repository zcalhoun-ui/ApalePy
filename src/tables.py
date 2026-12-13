import pandas as pd
import re
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from pathlib import Path
from stats import DescriptiveStats

class Tables:
    def __init__(self, dataframe, title = "Title", note = "Note: NA", dropNA: bool = False, output_dir: Path | None = None,):
        self.table_count = []
        self.title = title
        self.note = note
        self.dataframe = dataframe
        self.stats = DescriptiveStats(dataframe, dropNA=dropNA)
        self.output_dir = (
            Path(output_dir)
            if output_dir is not None
            else Path.home()/ "Documents" / "ApalePy_exports"
        )

    def median_table(self, *columns: str) -> pd.DataFrame:
        """Takes one or more column names and returns a median summary DataFrame."""
        medians_dict = self.stats.median(*columns)
        summary_df = pd.DataFrame(
            list(medians_dict.items()),
            columns=["Variable", "Median"],
        )
        return summary_df
    def apa_summary(self, *columns: str) -> pd.dataframe:
        '''builds summary table for numerical variables'''
        # rename variable names using styling function here
        mean_dict = self.stats.mean(*columns)
        medians_dict = self.stats.median(*columns)
        sd_dict = self.stats.stdev(*columns)
        minmax_dict = self.stats.minmax(*columns)
        summary_df = pd.DataFrame([
        (
            col,
            f"{mean_dict[col]} ({sd_dict[col]})",
            f"{medians_dict[col]} [{minmax_dict[col][0]}, {minmax_dict[col][1]}]",
        )
        for col in columns
    ],
    columns=["Variable", "M (SD)", "Mdn [Min, Max]"])
        return summary_df
    
    def _format_apa_header(self, paragraph, header_text: str) -> None:
                """Italicizes APA statistical abbreviations (M, SD, Mdn, Min, Max) in column headers."""
                tokens = ["Mdn", "SD", "M", "Min", "Max"]
                # Split while preserving tokens so only statistical abbreviations are italicized
                parts = re.split(r"\b(Mdn|SD|M|Min|Max)\b", header_text)
                for part in parts:
                    if not part:
                        continue
                    run = paragraph.add_run(part)
                    if part in tokens:
                        run.italic = True
        
    def to_docx(self, df: pd.DataFrame, filename: str = "summary_table.docx", output_dir: str | Path | None = None,
                 table_number: int = 1, title: str = "Descriptive Statistics", note: str | None = None,) -> None:
        """Helper method to write a DataFrame into a formatted Word (.docx) table."""
        doc = Document()
        table = doc.add_table(rows=1, cols=len(df.columns))
        target_dir = Path(output_dir) if output_dir is not None else self.output_dir
        file_path = self.make_dir(target_dir, filename)

        style = doc.styles["Normal"]
        style.font.name = "Times New Roman"
        style.font.size = Pt(12)

        num_p = doc.add_paragraph()
        num_p.paragraph_format.space_after = Pt(6)
        num_run = num_p.add_run(f"Table {table_number}")
        num_run.bold = True

        title_p = doc.add_paragraph()
        title_p.paragraph_format.space_after = Pt(6)
        title_run = title_p.add_run(title)
        title_run.italic = True

        table = doc.add_table(rows=1, cols=len(df.columns))
        table.autofit = True
        self._set_apa_borders(table)

        # Write header row
        header_cells = table.rows[0].cells
        for col_idx, col_name in enumerate(df.columns):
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
        return file_path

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
    def make_dir(self, output_dir: str | Path, filename: str) -> Path:
        """Creates the target directory if needed and returns the full .docx file path."""
        save_dir = Path(output_dir)
        save_dir.mkdir(parents=True, exist_ok=True)
        file_path = save_dir / filename

        if file_path.suffix.lower() != ".docx":
            file_path = file_path.with_suffix(".docx")
        
        print(f"Your file {filename} has successfully generated and can be found in your files at {file_path}")
        return file_path
    
donner = pd.read_csv("donner.csv")
donner["age2"] = donner["age"] * 2
sim = Tables(donner, 1, dropNA= True)
summary_1 = sim.apa_summary("age", "age2")
sim.to_docx(
    summary_1,
    filename="table1_summary.docx",
    table_number=1,
    title="Descriptive Statistics for Study Variables",
    note="N = 450.")
