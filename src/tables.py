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

    def apa_summary(self, *columns: str, decimals: int = 2) -> pd.dataframe:
        '''builds summary table for numerical variables'''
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
         '''builds summary table for categorical participant characteristics'''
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
         


    def to_docx(self, df: pd.DataFrame, filename: str = "summary_table.docx", output_dir: str | Path | None = None,
                 table_number: int = 1, title: str = "Descriptive Statistics", note: str | None = None,) -> None:
        """Helper method to write a DataFrame into a formatted Word (.docx) table."""
        doc = Document()
        table = doc.add_table(rows=1, cols=len(df.columns))
        target_dir = Path(self.output_dir)
        file_path = self._make_dir(target_dir, filename)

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
    def _make_dir(self, target_dir, filename) -> Path:
            """Creates the target directory if needed and returns the full .docx file path."""
            save_dir = Path(self.output_dir)
            save_dir.mkdir(parents=True, exist_ok=True)
            file_path = save_dir / filename
    
            if file_path.suffix.lower() != ".docx":
                file_path = file_path.with_suffix(".docx")
            
            print(f"Your file {filename} has successfully generated and can be found in your files at {file_path}")
            return file_path
    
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
    
donner = pd.read_csv("donner.csv")
donner["age2"] = donner["age"] * 2
sim2 = Tables(donner, 1, dropNA= True, )
participants = sim2.apa_summary("age", "age2")
sim2.to_docx(participants, title = "Descriptive Statistics for Donner Party", note = "N = 73")
