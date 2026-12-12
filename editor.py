import sys
import os
import re
import json
import markdown
from bs4 import BeautifulSoup
from markdownify import markdownify as md_convert
from pygments.formatters import HtmlFormatter

import docx
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

# === DOCX ===
try:
    import pypandoc
    _HAS_PYPANDOC = True
except ImportError:
    _HAS_PYPANDOC = False
# === /DOCX ===

from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QTextEdit, QSplitter, QFileDialog, QMessageBox, QStatusBar,
    QDialog, QFormLayout, QComboBox, QSpinBox, QDialogButtonBox, QPushButton,
    QCheckBox, QGroupBox, QLabel, QTabWidget
)
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtWebEngineCore import QWebEnginePage, QWebEngineScript, QWebEngineSettings
from PyQt6.QtCore import (
    Qt, QUrl, QTimer, QBuffer, QIODevice, QMarginsF, QSizeF, QRegularExpression
)
from PyQt6.QtGui import (
    QAction, QKeySequence, QPageLayout, QPageSize, QSyntaxHighlighter,
    QTextCharFormat, QFont, QColor, QCloseEvent
)
from PyQt6.QtPdf import QPdfDocument
from PyQt6.QtPdfWidgets import QPdfView

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from locales import LANGUAGES, tr

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
KATEX_DIR = os.path.join(BASE_DIR, "katex")
CONFIG_FILE = os.path.join(BASE_DIR, "config.json")
APP_VERSION = "3.1"
APP_NAME = "MarkKISS"

DEFAULT_SETTINGS = {
    "font_family": "system",
    "text_align": "left",
    "font_size": 16,
    "max_width": 900,
    "language": "en"
}

DEFAULT_PDF_SETTINGS = {
    "page_size": "A4",
    "orientation": "portrait",
    "margin_top": 20,
    "margin_bottom": 20,
    "margin_left": 20,
    "margin_right": 20,
    "page_numbers": True
}


# ---------------------------------------------------------------------------
# Settings
# ---------------------------------------------------------------------------

def load_settings():
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                return {**DEFAULT_SETTINGS, **data.get("text", {})}
        except Exception:
            pass
    return DEFAULT_SETTINGS.copy()


def load_pdf_settings():
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                return {**DEFAULT_PDF_SETTINGS, **data.get("pdf", {})}
        except Exception:
            pass
    return DEFAULT_PDF_SETTINGS.copy()


def save_settings(settings, pdf_settings):
    data = {"text": settings, "pdf": pdf_settings}
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def _read_local_file(filename):
    path = os.path.join(KATEX_DIR, filename)
    if not os.path.exists(path):
        return f"/* File not found: {filename} */"
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def apply_perfect_gost(docx_path):
    """Принудительно применяет идеальные стили ГОСТ ко ВСЕМ элементам документа."""
    try:
        doc = docx.Document(docx_path)
    except Exception as e:
        print(f"Ошибка открытия DOCX: {e}")
        return

    # === ЭТАП 1: Жесткая настройка базовых стилей (включая Compact) ===
    for style in doc.styles:
        if style.type == docx.enum.style.WD_STYLE_TYPE.PARAGRAPH:
            # Нас интересуют стили списков и текста
            if style.name in ['Normal', 'Compact', 'Body Text', 'First Paragraph', 'List Paragraph', 'List Number', 'List Bullet']:
                font = style.font
                font.name = 'Times New Roman'
                font.size = Pt(14)
                font.color.rgb = docx.shared.RGBColor(0, 0, 0)
                font.bold = False
                font.italic = False
                
                # Прописываем шрифт на уровне XML стиля (чтобы Word точно понял)
                rPr = style.element.get_or_add_rPr()
                rFonts = rPr.find(qn('w:rFonts'))
                if rFonts is None:
                    rFonts = OxmlElement('w:rFonts')
                    rPr.append(rFonts)
                rFonts.set(qn('w:ascii'), 'Times New Roman')
                rFonts.set(qn('w:hAnsi'), 'Times New Roman')

    # === ЭТАП 2: Настройка абзацев (текст, списки, заголовки, код) ===
    for p in doc.paragraphs:
        style_name = p.style.name.lower()
        
        is_heading = 'heading' in style_name or style_name == 'title'
        is_code = 'source code' in style_name or 'verbatim' in style_name
        
        # Сбрасываем отступы
        p.paragraph_format.left_indent = Cm(0)
        p.paragraph_format.first_line_indent = Cm(0)

        if is_heading:
            p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.line_spacing = 1.5
            p.paragraph_format.space_before = Pt(12)
            p.paragraph_format.space_after = Pt(12)
            
            for run in p.runs:
                run.font.name = 'Times New Roman'
                run.font.color.rgb = docx.shared.RGBColor(0, 0, 0)
                run.font.italic = False
                run.font.bold = True
                if 'heading 1' in style_name:
                    run.font.size = Pt(16)
                else:
                    run.font.size = Pt(14)

        elif is_code:
            p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.line_spacing = 1.0
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            
            for run in p.runs:
                run.font.name = 'Consolas'
                run.font.size = Pt(11)
                run.font.color.rgb = docx.shared.RGBColor(0, 0, 0)
                run.font.italic = False

        else:
            # === ТЕКСТ И СПИСКИ ===
            p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.line_spacing = 1.5
            
            # Проверяем, это список или нет
            is_list = ('compact' in style_name or 'list' in style_name or 'number' in style_name)
            
            if is_list:
                p.paragraph_format.first_line_indent = Cm(0)
                p.paragraph_format.left_indent = Cm(1.25)
                p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
            else:
                p.paragraph_format.first_line_indent = Cm(1.25)

            for run in p.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(14)
                run.font.color.rgb = docx.shared.RGBColor(0, 0, 0)
                run.font.italic = False

    # === ЭТАП 3: Настройка таблиц ===
    for table in doc.tables:
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        
        tblPr = table._tbl.tblPr
        borders = OxmlElement('w:tblBorders')
        for edge in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
            element = OxmlElement(f'w:{edge}')
            element.set(qn('w:val'), 'single')
            element.set(qn('w:sz'), '4')
            element.set(qn('w:space'), '0')
            element.set(qn('w:color'), 'auto')
            borders.append(element)
        tblPr.append(borders)
        
        for row in table.rows:
            for cell in row.cells:
                cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
                for paragraph in cell.paragraphs:
                    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    paragraph.paragraph_format.first_line_indent = None
                    paragraph.paragraph_format.left_indent = Cm(0)
                    paragraph.paragraph_format.line_spacing = 1.0
                    for run in paragraph.runs:
                        run.font.name = 'Times New Roman'
                        run.font.size = Pt(14)
                        run.font.color.rgb = docx.shared.RGBColor(0, 0, 0)
                        run.font.italic = False
                        run.font.bold = False

    doc.save(docx_path)

# ---------------------------------------------------------------------------
# HTML -> Markdown
# ---------------------------------------------------------------------------

def restore_latex(html: str) -> str:
    if not html:
        return html
    try:
        soup = BeautifulSoup(html, "html.parser")
    except Exception:
        return html

    for ann in soup.select('annotation[encoding="application/x-tex"]'):
        tex = ann.get_text()
        parent_math = ann.find_parent("math")
        if parent_math is None:
            continue
        display = (parent_math.get("display") == "block")
        wrapper = f"$${tex}$$" if display else f"${tex}$"
        parent_math.replace_with(wrapper)
    return str(soup)


def _promote_bold_blocks_to_headings(html: str) -> str:
    try:
        soup = BeautifulSoup(html, "html.parser")
    except Exception:
        return html

    candidates = soup.find_all(["div", "p", "span"])
    existing_levels = [int(t.name[1]) for t in soup.find_all(re.compile(r"^h[1-6]$"))]
    next_level = (max(existing_levels) + 1) if existing_levels else 1
    next_level = min(next_level, 6)

    for block in candidates:
        if block.find_parent(["blockquote", "li", "pre", "code", "table"]):
            continue
        text = block.get_text(strip=True)
        if not text or len(text) > 200:
            continue
        if text.startswith("#"):
            continue

        style = block.get("style", "").lower().replace(" ", "")
        classes = " ".join(block.get("class", [])).lower()

        is_heading = False
        level_hint = None

        for cls, lvl in (
            ("text-4xl", 1), ("text-3xl", 1), ("text-2xl", 2),
            ("text-xl", 3), ("text-lg", 4),
            ("font-bold", None), ("font-semibold", None), ("font-extrabold", None),
        ):
            if cls in classes:
                if lvl is not None:
                    is_heading = True
                    level_hint = lvl if level_hint is None else min(level_hint, lvl)
                else:
                    is_heading = True

        m = re.search(r"font-size:(\d+(?:\.\d+)?)px", style)
        if m:
            px = float(m.group(1))
            if px >= 24:
                is_heading, level_hint = True, 1
            elif px >= 20:
                is_heading, level_hint = True, 2
            elif px >= 18:
                is_heading, level_hint = True, 3
            elif px >= 16 and "font-weight:bold" in style:
                is_heading, level_hint = True, 4

        if not is_heading:
            if re.search(r"font-weight:(bold|700|800|900)", style) and len(text) <= 120:
                is_heading = True

        if not is_heading and block.name in ("p", "div"):
            kids = [c for c in block.contents if getattr(c, "name", None)]
            if len(kids) == 1 and kids[0].name in ("strong", "b") and len(text) <= 120:
                is_heading = True

        if not is_heading:
            continue

        if level_hint is not None:
            lvl = level_hint
        else:
            lvl = next_level
            next_level = min(next_level + 1, 6)

        new_tag = soup.new_tag(f"h{lvl}")
        for child in list(block.contents):
            new_tag.append(child.extract())
        block.replace_with(new_tag)

    return str(soup)


def html_to_markdown(html: str) -> str:
    if not html:
        return ""
    html = restore_latex(html)
    html = _promote_bold_blocks_to_headings(html)
    text = md_convert(
        html,
        heading_style="ATX",
        bullets="-",
        strong_em_symbol="*",
        escape_underscores=False,
        escape_asterisks=False,
        strip=["script", "style", "noscript", "svg"],
    )
    if not text:
        return ""
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = "\n".join(line.rstrip() for line in text.split("\n"))
    return text.strip() + "\n"


# ---------------------------------------------------------------------------
# Syntax highlighting
# ---------------------------------------------------------------------------

class MarkdownHighlighter(QSyntaxHighlighter):
    def __init__(self, document):
        super().__init__(document)
        self.rules = []

        fmt_h = QTextCharFormat()
        fmt_h.setFontWeight(QFont.Weight.Bold)
        fmt_h.setForeground(QColor("#61AFEF"))
        self.rules.append((QRegularExpression(r"^#{1,6}\s.*$"), fmt_h))

        fmt_b = QTextCharFormat()
        fmt_b.setFontWeight(QFont.Weight.Bold)
        fmt_b.setForeground(QColor("#E5C07B"))
        self.rules.append((QRegularExpression(r"\*\*[^\*]+\*\*"), fmt_b))

        fmt_i = QTextCharFormat()
        fmt_i.setFontItalic(True)
        fmt_i.setForeground(QColor("#ABB2BF"))
        self.rules.append((QRegularExpression(r"(?<!\*)\*[^\*]+\*(?!\*)"), fmt_i))

        fmt_c = QTextCharFormat()
        fmt_c.setFontFamily("Consolas")
        fmt_c.setForeground(QColor("#E06C75"))
        self.rules.append((QRegularExpression(r"`[^`]+`"), fmt_c))

        fmt_l = QTextCharFormat()
        fmt_l.setForeground(QColor("#61AFEF"))
        fmt_l.setFontUnderline(True)
        self.rules.append((QRegularExpression(r"\[[^\]]+\]\([^\)]+\)"), fmt_l))

        fmt_f = QTextCharFormat()
        fmt_f.setForeground(QColor("#C678DD"))
        fmt_f.setFontFamily("Consolas")
        self.rules.append((QRegularExpression(r"\$\$[^\$]+\$\$"), fmt_f))
        self.rules.append((QRegularExpression(r"(?<!\$)\$[^\$\n]+\$(?!\$)"), fmt_f))

        self.fmt_codeblock = QTextCharFormat()
        self.fmt_codeblock.setFontFamily("Consolas")
        self.fmt_codeblock.setForeground(QColor("#98C379"))

    def highlightBlock(self, text):
        for pattern, fmt in self.rules:
            it = pattern.globalMatch(text)
            while it.hasNext():
                m = it.next()
                self.setFormat(m.capturedStart(), m.capturedLength(), fmt)

        self.setCurrentBlockState(0)
        if self.previousBlockState() == 1:
            start = 0
            end = text.find("```")
            if end == -1:
                self.setFormat(0, len(text), self.fmt_codeblock)
                self.setCurrentBlockState(1)
                return
            else:
                self.setFormat(0, end + 3, self.fmt_codeblock)
                return
        idx = text.find("```")
        if idx != -1:
            self.setFormat(idx, len(text) - idx, self.fmt_codeblock)
            self.setCurrentBlockState(1)


class MarkdownTextEdit(QTextEdit):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.highlighter = MarkdownHighlighter(self.document())
        font = QFont("Consolas", 11)
        self.setFont(font)

    def insertFromMimeData(self, source):
        if source is not None and source.hasHtml():
            try:
                md_text = html_to_markdown(source.html())
                if md_text.strip():
                    cursor = self.textCursor()
                    cursor.insertText(md_text)
                    return
            except Exception:
                pass
        super().insertFromMimeData(source)


# ---------------------------------------------------------------------------
# Dialogs
# ---------------------------------------------------------------------------

class SettingsDialog(QDialog):
    def __init__(self, parent=None, settings=None):
        super().__init__(parent)
        self.settings = settings or DEFAULT_SETTINGS.copy()
        self.lang = self.settings.get("language", "en")
        self.setWindowTitle(tr(self.lang, "dialog_settings_title"))
        layout = QFormLayout(self)

        self.font_combo = QComboBox()
        self.font_combo.addItem(tr(self.lang, "font_system"))
        self.font_combo.addItems(["Times New Roman", "Arial", "Georgia", "Courier New"])
        font_map = {"system": 0, "Times New Roman": 1, "Arial": 2, "Georgia": 3, "Courier New": 4}
        self.font_combo.setCurrentIndex(font_map.get(self.settings["font_family"], 0))
        layout.addRow(tr(self.lang, "label_font"), self.font_combo)

        self.align_combo = QComboBox()
        self.align_combo.addItem(tr(self.lang, "align_left"))
        self.align_combo.addItem(tr(self.lang, "align_justify"))
        self.align_combo.addItem(tr(self.lang, "align_center"))
        align_map = {"left": 0, "justify": 1, "center": 2}
        self.align_combo.setCurrentIndex(align_map.get(self.settings["text_align"], 0))
        layout.addRow(tr(self.lang, "label_align"), self.align_combo)

        self.size_spin = QSpinBox()
        self.size_spin.setRange(10, 32)
        self.size_spin.setValue(self.settings["font_size"])
        layout.addRow(tr(self.lang, "label_font_size"), self.size_spin)

        self.width_spin = QSpinBox()
        self.width_spin.setRange(400, 2000)
        self.width_spin.setSingleStep(50)
        self.width_spin.setValue(self.settings["max_width"])
        self.width_spin.setSuffix(" px")
        layout.addRow(tr(self.lang, "label_text_width"), self.width_spin)

        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addRow(buttons)

    def get_settings(self):
        fonts = ["system", "Times New Roman", "Arial", "Georgia", "Courier New"]
        aligns = ["left", "justify", "center"]
        return {
            "font_family": fonts[self.font_combo.currentIndex()],
            "text_align": aligns[self.align_combo.currentIndex()],
            "font_size": self.size_spin.value(),
            "max_width": self.width_spin.value()
        }


class PdfExportDialog(QDialog):
    PAGE_SIZES = [
        ("A4 (210 × 297 mm)", "A4"),
        ("Letter (216 × 279 mm)", "Letter"),
        ("Legal (216 × 356 mm)", "Legal"),
        ("A3 (297 × 420 mm)", "A3"),
        ("A5 (148 × 210 mm)", "A5"),
    ]

    def __init__(self, parent=None, settings=None, lang="en"):
        super().__init__(parent)
        self.settings = settings or DEFAULT_PDF_SETTINGS.copy()
        self.lang = lang
        self.setWindowTitle(tr(self.lang, "dialog_pdf_title"))
        layout = QVBoxLayout(self)

        page_group = QGroupBox(tr(self.lang, "group_page"))
        page_layout = QFormLayout(page_group)
        self.size_combo = QComboBox()
        for label, key in self.PAGE_SIZES:
            self.size_combo.addItem(label, key)
        for i, (_, key) in enumerate(self.PAGE_SIZES):
            if key == self.settings.get("page_size", "A4"):
                self.size_combo.setCurrentIndex(i)
                break
        page_layout.addRow(tr(self.lang, "label_format"), self.size_combo)

        self.orientation_combo = QComboBox()
        self.orientation_combo.addItem(tr(self.lang, "orient_portrait"), "portrait")
        self.orientation_combo.addItem(tr(self.lang, "orient_landscape"), "landscape")
        if self.settings.get("orientation", "portrait") == "landscape":
            self.orientation_combo.setCurrentIndex(1)
        page_layout.addRow(tr(self.lang, "label_orientation"), self.orientation_combo)
        layout.addWidget(page_group)

        margins_group = QGroupBox(tr(self.lang, "group_margins"))
        margins_layout = QFormLayout(margins_group)
        self.top_spin = QSpinBox(); self.top_spin.setRange(0, 100); self.top_spin.setValue(self.settings.get("margin_top", 20))
        margins_layout.addRow(tr(self.lang, "label_margin_top"), self.top_spin)
        self.bottom_spin = QSpinBox(); self.bottom_spin.setRange(0, 100); self.bottom_spin.setValue(self.settings.get("margin_bottom", 20))
        margins_layout.addRow(tr(self.lang, "label_margin_bottom"), self.bottom_spin)
        self.left_spin = QSpinBox(); self.left_spin.setRange(0, 100); self.left_spin.setValue(self.settings.get("margin_left", 20))
        margins_layout.addRow(tr(self.lang, "label_margin_left"), self.left_spin)
        self.right_spin = QSpinBox(); self.right_spin.setRange(0, 100); self.right_spin.setValue(self.settings.get("margin_right", 20))
        margins_layout.addRow(tr(self.lang, "label_margin_right"), self.right_spin)
        layout.addWidget(margins_group)

        self.page_numbers_check = QCheckBox(tr(self.lang, "check_page_numbers"))
        self.page_numbers_check.setChecked(self.settings.get("page_numbers", True))
        layout.addWidget(self.page_numbers_check)

        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)

    def get_settings(self):
        return {
            "page_size": self.size_combo.currentData(),
            "orientation": self.orientation_combo.currentData(),
            "margin_top": self.top_spin.value(),
            "margin_bottom": self.bottom_spin.value(),
            "margin_left": self.left_spin.value(),
            "margin_right": self.right_spin.value(),
            "page_numbers": self.page_numbers_check.isChecked(),
        }


class PdfPreviewDialog(QDialog):
    def __init__(self, pdf_data: bytes, parent=None, suggested_name: str = "document.pdf", lang="en"):
        super().__init__(parent)
        self.pdf_data = pdf_data
        self.suggested_name = suggested_name
        self.saved_path = None
        self.lang = lang
        self.setWindowTitle(tr(self.lang, "pdf_preview_title"))
        self.resize(1000, 800)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        self.pdf_view = QPdfView(self)
        self.pdf_view.setPageMode(QPdfView.PageMode.MultiPage)
        self.pdf_view.setZoomMode(QPdfView.ZoomMode.FitToWidth)
        self.pdf_view.setStyleSheet("background-color: #525252;")

        self.document = QPdfDocument(self)
        self._buffer = QBuffer(self)
        self._buffer.setData(pdf_data)
        self._buffer.open(QIODevice.OpenModeFlag.ReadOnly)
        self.document.load(self._buffer)
        self.pdf_view.setDocument(self.document)
        layout.addWidget(self.pdf_view, 1)

        buttons = QDialogButtonBox(self)
        save_btn = buttons.addButton(tr(self.lang, "btn_save"), QDialogButtonBox.ButtonRole.AcceptRole)
        cancel_btn = buttons.addButton(tr(self.lang, "btn_cancel"), QDialogButtonBox.ButtonRole.RejectRole)
        save_btn.clicked.connect(self._on_save)
        cancel_btn.clicked.connect(self.reject)
        layout.addWidget(buttons)

    def _on_save(self):
        path, _ = QFileDialog.getSaveFileName(
            self, tr(self.lang, "save_pdf_title"), self.suggested_name, "PDF (*.pdf)"
        )
        if not path:
            return
        try:
            with open(path, 'wb') as f:
                f.write(self.pdf_data)
        except Exception as e:
            QMessageBox.critical(self, tr(self.lang, "error"), tr(self.lang, "error_save_pdf", e=e))
            return
        self.saved_path = path
        self.accept()


# ---------------------------------------------------------------------------
# Document tab
# ---------------------------------------------------------------------------

class DocumentTab(QWidget):
    """A single tab: editor + preview + file state."""

    def __init__(self, window: "MarkdownEditor", text: str = "", path: str | None = None):
        super().__init__()
        self.window = window
        self.current_file = path
        self._modified = False
        self._loading = False
        self._sync_scroll_lock = False
        self._preview_timer = QTimer(self)
        self._preview_timer.setSingleShot(True)
        self._preview_timer.timeout.connect(self.update_preview)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        self.splitter = QSplitter(Qt.Orientation.Horizontal)

        left = QWidget()
        left_l = QVBoxLayout(left)
        left_l.setContentsMargins(4, 4, 4, 4)
        self.editor = MarkdownTextEdit()
        self.editor.setPlaceholderText(tr(self.window.settings.get("language", "en"), "placeholder"))
        self.editor.textChanged.connect(self._on_text_changed)
        left_l.addWidget(self.editor)

        right = QWidget()
        right_l = QVBoxLayout(right)
        right_l.setContentsMargins(4, 4, 4, 4)
        self.preview = QWebEngineView()
        self.preview.settings().setAttribute(
            QWebEngineSettings.WebAttribute.ShowScrollBars, False
        )
        right_l.addWidget(self.preview)
        self.preview.settings().setAttribute(
            QWebEngineSettings.WebAttribute.LocalContentCanAccessRemoteUrls, True
        )
        self.preview.settings().setAttribute(
            QWebEngineSettings.WebAttribute.LocalContentCanAccessFileUrls, True
        )

        self.splitter.addWidget(left)
        self.splitter.addWidget(right)
        self.splitter.setSizes([600, 600])
        layout.addWidget(self.splitter)

        self.editor.verticalScrollBar().valueChanged.connect(self._on_editor_scrolled)
        self._scroll_poll_timer = QTimer(self)
        self._scroll_poll_timer.setInterval(100)
        self._scroll_poll_timer.timeout.connect(self._poll_preview_scroll)
        self._scroll_poll_timer.start()

        if text:
            self._loading = True
            self.editor.setPlainText(text)
            self._loading = False
        self.update_preview()

    def is_modified(self) -> bool:
        return self._modified

    def display_name(self) -> str:
        if self.current_file:
            return os.path.basename(self.current_file)
        return tr(self.window.settings.get("language", "en"), "new_doc")

    def tab_title(self) -> str:
        return ("*" if self._modified else "") + self.display_name()

    def mark_saved(self, path: str):
        self.current_file = path
        self._modified = False
        self.window.refresh_tab_title(self)
        self.window.update_title_and_status()

    def set_text(self, text: str):
        self._loading = True
        self.editor.setPlainText(text)
        self._loading = False
        self._modified = False
        self.update_preview()
        self.window.refresh_tab_title(self)

    def _on_text_changed(self):
        if not self._loading and not self._modified:
            self._modified = True
            self.window.refresh_tab_title(self)
            self.window.update_title_and_status()
        self._preview_timer.stop()
        self._preview_timer.start(300)

    def _on_editor_scrolled(self, value):
        if self._sync_scroll_lock:
            return
        sb = self.editor.verticalScrollBar()
        if sb.maximum() <= 0:
            return
        ratio = value / sb.maximum()
        self._sync_scroll_lock = True
        js = f"""
        (function() {{
            var el = document.scrollingElement || document.documentElement;
            var max = el.scrollHeight - el.clientHeight;
            if (max > 0) window.scrollTo(0, max * {ratio:.6f});
        }})();
        """
        self.preview.page().runJavaScript(js)
        QTimer.singleShot(50, lambda: setattr(self, '_sync_scroll_lock', False))

    def _poll_preview_scroll(self):
        if self._sync_scroll_lock:
            return
        js = """
        (function() {
            var el = document.scrollingElement || document.documentElement;
            var max = el.scrollHeight - el.clientHeight;
            if (max <= 0) return null;
            return el.scrollTop / max;
        })();
        """
        def cb(ratio):
            if ratio is None or self._sync_scroll_lock:
                return
            sb = self.editor.verticalScrollBar()
            if sb.maximum() <= 0:
                return
            self._sync_scroll_lock = True
            sb.setValue(int(ratio * sb.maximum()))
            QTimer.singleShot(50, lambda: setattr(self, '_sync_scroll_lock', False))
        self.preview.page().runJavaScript(js, cb)

    def update_preview(self):
        text = self.editor.toPlainText()
        lang = self.window.settings.get("language", "en")
        if not text.strip():
            self.preview.setHtml(
                f"<p style='color:#999;'>{tr(lang, 'preview_empty')}</p>"
            )
            return
        try:
            js_get_scroll = """
            (function() {
                var el = document.scrollingElement || document.documentElement;
                var max = el.scrollHeight - el.clientHeight;
                if (max <= 0) return "0";
                return (el.scrollTop / max).toString();
            })();
            """
            def on_scroll_saved(ratio):
                body = self.window._convert_markdown_to_html(text)
                html = self.window._wrap_html(body, for_print=False)
                scroll_js = f"""
                <script>
                window.addEventListener('load', function() {{
                    var el = document.scrollingElement || document.documentElement;
                    var max = el.scrollHeight - el.clientHeight;
                    if (max > 0) window.scrollTo(0, max * {ratio});
                }});
                </script>
                """
                html = html.replace("</body>", scroll_js + "</body>")
                base_url = QUrl.fromLocalFile(KATEX_DIR + os.sep)
                self.preview.setHtml(html, base_url)
            self.preview.page().runJavaScript(js_get_scroll, on_scroll_saved)
        except Exception as e:
            self.preview.setHtml(f"<p style='color:red;'>{tr(lang, 'preview_error', e=e)}</p>")


# ---------------------------------------------------------------------------
# Main window
# ---------------------------------------------------------------------------

class MarkdownEditor(QMainWindow):
    def __init__(self):
        super().__init__()
        self.settings = load_settings()
        self.pdf_settings = load_pdf_settings()
        self.lang = self.settings.get("language", "en")
        self._last_dir = self.settings.get("last_dir", BASE_DIR)
        self.setWindowTitle(
            tr(self.lang, "window_title", name=APP_NAME, version=APP_VERSION)
        )
        self.resize(1200, 800)
        self._init_ui()
        self._init_menu()
        self._add_new_tab()
        self._startup_tab_consumed = False
        self.update_title_and_status()

    # ------------------------------------------------------------------
    # UI
    # ------------------------------------------------------------------
    def _init_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        layout.setContentsMargins(0, 0, 0, 0)

        self.tabs = QTabWidget()
        self.tabs.setTabsClosable(True)
        self.tabs.setMovable(True)
        self.tabs.setDocumentMode(True)
        self.tabs.tabCloseRequested.connect(self._close_tab_at)
        self.tabs.currentChanged.connect(self._on_tab_changed)
        layout.addWidget(self.tabs)

        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.file_label = QLabel("")
        self.status_bar.addPermanentWidget(self.file_label)

    def _init_menu(self):
        menubar = self.menuBar()
        menubar.clear()
        lang = self.lang

        file_menu = menubar.addMenu(tr(lang, "menu_file"))

        new_action = QAction(tr(lang, "action_new"), self)
        new_action.setShortcut(QKeySequence.StandardKey.New)
        new_action.triggered.connect(self._new_file)
        file_menu.addAction(new_action)

        open_action = QAction(tr(lang, "action_open"), self)
        open_action.setShortcut(QKeySequence.StandardKey.Open)
        open_action.triggered.connect(self._open_file)
        file_menu.addAction(open_action)

        save_action = QAction(tr(lang, "action_save"), self)
        save_action.setShortcut(QKeySequence.StandardKey.Save)
        save_action.triggered.connect(self._save_file)
        file_menu.addAction(save_action)

        save_as_action = QAction(tr(lang, "action_save_as"), self)
        save_as_action.setShortcut(QKeySequence.StandardKey.SaveAs)
        save_as_action.triggered.connect(self._save_file_as)
        file_menu.addAction(save_as_action)

        file_menu.addSeparator()

        close_tab_action = QAction(tr(lang, "action_close_tab"), self)
        close_tab_action.setShortcut(QKeySequence("Ctrl+W"))
        close_tab_action.triggered.connect(self._close_current_tab)
        file_menu.addAction(close_tab_action)

        file_menu.addSeparator()

        export_pdf_action = QAction(tr(lang, "action_export_pdf"), self)
        export_pdf_action.setShortcut(QKeySequence("Ctrl+Shift+P"))
        export_pdf_action.triggered.connect(self._export_pdf)
        file_menu.addAction(export_pdf_action)

        # === DOCX ===
        export_docx_action = QAction(tr(lang, "action_export_docx"), self)
        export_docx_action.setShortcut(QKeySequence("Ctrl+Shift+D"))
        export_docx_action.triggered.connect(self._export_docx)
        file_menu.addAction(export_docx_action)
        # === /DOCX ===

        file_menu.addSeparator()

        exit_action = QAction(tr(lang, "action_exit"), self)
        exit_action.setShortcut(QKeySequence.StandardKey.Quit)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        edit_menu = menubar.addMenu(tr(lang, "menu_edit"))

        undo_action = QAction(tr(lang, "action_undo"), self)
        undo_action.setShortcut(QKeySequence.StandardKey.Undo)
        undo_action.triggered.connect(self._undo)
        edit_menu.addAction(undo_action)

        redo_action = QAction(tr(lang, "action_redo"), self)
        redo_action.setShortcut(QKeySequence.StandardKey.Redo)
        redo_action.triggered.connect(self._redo)
        edit_menu.addAction(redo_action)

        edit_menu.addSeparator()

        paste_md_action = QAction(tr(lang, "action_paste_md"), self)
        paste_md_action.setShortcut(QKeySequence("Ctrl+Shift+V"))
        paste_md_action.triggered.connect(self._paste_as_markdown)
        edit_menu.addAction(paste_md_action)

        edit_menu.addSeparator()

        next_tab_action = QAction(tr(lang, "action_next_tab"), self)
        next_tab_action.setShortcut(QKeySequence("Ctrl+Tab"))
        next_tab_action.triggered.connect(lambda: self._next_tab(+1))
        edit_menu.addAction(next_tab_action)

        prev_tab_action = QAction(tr(lang, "action_prev_tab"), self)
        prev_tab_action.setShortcut(QKeySequence("Ctrl+Shift+Tab"))
        prev_tab_action.triggered.connect(lambda: self._next_tab(-1))
        edit_menu.addAction(prev_tab_action)

        settings_menu = menubar.addMenu(tr(lang, "menu_settings"))

        config_action = QAction(tr(lang, "action_text_settings"), self)
        config_action.triggered.connect(self._open_settings)
        settings_menu.addAction(config_action)

        pdf_config_action = QAction(tr(lang, "action_pdf_settings"), self)
        pdf_config_action.triggered.connect(self._open_pdf_settings)
        settings_menu.addAction(pdf_config_action)

        # Language submenu under Settings menu
        lang_menu = settings_menu.addMenu(tr(lang, "menu_language"))
        lang_group = []
        for code, name in LANGUAGES:
            action = QAction(name, self)
            action.setCheckable(True)
            action.setChecked(code == lang)
            action.triggered.connect(lambda checked, c=code: self._change_language(c))
            lang_menu.addAction(action)
            lang_group.append(action)
        self._lang_actions = lang_group

        help_menu = menubar.addMenu(tr(lang, "menu_help"))
        about_action = QAction(tr(lang, "action_about"), self)
        about_action.triggered.connect(self._show_about)
        help_menu.addAction(about_action)

    def _change_language(self, code: str):
        if code == self.lang:
            return
        self.lang = code
        self.settings["language"] = code
        save_settings(self.settings, self.pdf_settings)
        # Update UI texts that depend on language
        self._init_menu()
        for i in range(self.tabs.count()):
            tab = self.tabs.widget(i)
            if tab:
                tab.editor.setPlaceholderText(tr(code, "placeholder"))
                tab.update_preview()
                self.refresh_tab_title(tab)
        self.update_title_and_status()

    # ------------------------------------------------------------------
    # Tab handling
    # ------------------------------------------------------------------
    def current_tab(self) -> DocumentTab | None:
        return self.tabs.currentWidget()

    def _add_new_tab(self, text: str = "", path: str | None = None) -> DocumentTab:
        tab = DocumentTab(self, text, path)
        idx = self.tabs.addTab(tab, tab.tab_title())
        self.tabs.setTabToolTip(idx, path or tr(self.lang, "not_saved"))
        self.tabs.setCurrentIndex(idx)
        return tab

    def _is_pristine_tab(self, tab: DocumentTab | None) -> bool:
        return (
            tab is not None
            and tab.current_file is None
            and not tab.is_modified()
            and not tab.editor.toPlainText().strip()
        )

    def refresh_tab_title(self, tab: DocumentTab):
        idx = self.tabs.indexOf(tab)
        if idx != -1:
            self.tabs.setTabText(idx, tab.tab_title())
            self.tabs.setTabToolTip(idx, tab.current_file or tr(self.lang, "not_saved"))

    def _on_tab_changed(self, _idx):
        self.update_title_and_status()

    def _next_tab(self, step: int = 1):
        n = self.tabs.count()
        if n <= 1:
            return
        self.tabs.setCurrentIndex((self.tabs.currentIndex() + step) % n)

    def _close_tab_at(self, index: int):
        tab = self.tabs.widget(index)
        if tab is None:
            return
        if not self._maybe_save_changes(tab):
            return
        self.tabs.removeTab(index)
        tab.deleteLater()
        if self.tabs.count() == 0:
            self.close()
        else:
            self.update_title_and_status()

    def _close_current_tab(self):
        self._close_tab_at(self.tabs.currentIndex())

    def _undo(self):
        tab = self.current_tab()
        if tab:
            tab.editor.undo()

    def _redo(self):
        tab = self.current_tab()
        if tab:
            tab.editor.redo()

    # ------------------------------------------------------------------
    # Window title and status bar
    # ------------------------------------------------------------------
    def update_title_and_status(self):
        tab = self.current_tab()
        lang = self.lang
        if tab is None:
            self.file_label.setText("")
            self.setWindowTitle(
                tr(lang, "window_title", name=APP_NAME, version=APP_VERSION)
            )
            return
        name = tab.display_name()
        state = tr(lang, "state_modified") if tab.is_modified() else tr(lang, "state_saved")
        if tab.current_file:
            self.file_label.setText(f"  {name}  ({state})  ")
            self.setWindowTitle(
                tr(lang, "window_title_doc",
                   star="*" if tab.is_modified() else "",
                   name=name, app=APP_NAME)
            )
        else:
            has_text = bool(tab.editor.toPlainText().strip())
            self.file_label.setText(
                f"  {tr(lang, 'new_doc')}  ({tr(lang, 'not_saved')})  "
                if has_text else f"  {tr(lang, 'new_doc')}  "
            )
            self.setWindowTitle(
                tr(lang, "window_title_doc",
                   star="*" if has_text else "",
                   name=tr(lang, "new_doc"), app=APP_NAME)
                if has_text
                else tr(lang, "window_title", name=APP_NAME, version=APP_VERSION)
            )

    # ------------------------------------------------------------------
    # Saving / opening
    # ------------------------------------------------------------------
    def _maybe_save_changes(self, tab: DocumentTab | None = None) -> bool:
        tab = tab or self.current_tab()
        if tab is None or not tab.is_modified():
            return True
        self.tabs.setCurrentWidget(tab)
        reply = QMessageBox.question(
            tab, tr(self.lang, "unsaved_title"),
            tr(self.lang, "unsaved_text", name=tab.display_name()),
            QMessageBox.StandardButton.Save
            | QMessageBox.StandardButton.Discard
            | QMessageBox.StandardButton.Cancel,
        )
        if reply == QMessageBox.StandardButton.Save:
            self._save_file(tab)
            return not tab.is_modified()
        if reply == QMessageBox.StandardButton.Discard:
            return True
        return False

    def _new_file(self):
        self._add_new_tab()
        self.status_bar.showMessage(tr(self.lang, "status_new_memory"), 3000)

    def _open_file(self):
        path, _ = QFileDialog.getOpenFileName(
            self, tr(self.lang, "action_open"), self._last_dir,
            "Markdown (*.md *.markdown);;All files (*)"
        )
        if not path:
            return
            
        for i in range(self.tabs.count()):
            t = self.tabs.widget(i)
            if t.current_file and os.path.normcase(t.current_file) == os.path.normcase(path):
                self.tabs.setCurrentIndex(i)
                return
        try:
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
        except Exception as e:
            QMessageBox.critical(self, tr(self.lang, "error"),
                                 tr(self.lang, "error_open_file", e=e))
            return

        self._last_dir = os.path.dirname(path)
        self.settings["last_dir"] = self._last_dir
        save_settings(self.settings, self.pdf_settings)

        current = self.current_tab()
        if (
            not self._startup_tab_consumed
            and self.tabs.count() == 1
            and self._is_pristine_tab(current)
        ):
            self._startup_tab_consumed = True
            current.current_file = path
            current.set_text(content)
            self.refresh_tab_title(current)
            self.status_bar.showMessage(
                tr(self.lang, "status_opened", path=path), 3000
            )
        else:
            tab = self._add_new_tab(content, path)
            self.refresh_tab_title(tab)
            self.status_bar.showMessage(
                tr(self.lang, "status_opened", path=path), 3000
            )
        self.update_title_and_status()

    def _save_file(self, tab: DocumentTab | None = None):
        tab = tab or self.current_tab()
        if tab is None:
            return
        if tab.current_file:
            self._write_file(tab, tab.current_file)
        else:
            self._save_file_as(tab)

    def _save_file_as(self, tab: DocumentTab | None = None):
        tab = tab or self.current_tab()
        if tab is None:
            return
        start_path = tab.current_file or self._last_dir
        path, _ = QFileDialog.getSaveFileName(
            self, tr(self.lang, "action_save_as"), start_path,
            "Markdown (*.md);;All files (*)"
        )
        if path:
            self._last_dir = os.path.dirname(path)
            self.settings["last_dir"] = self._last_dir
            save_settings(self.settings, self.pdf_settings)
            self._write_file(tab, path)

    def _write_file(self, tab: DocumentTab, path: str):
        try:
            with open(path, 'w', encoding='utf-8') as f:
                f.write(tab.editor.toPlainText())
        except Exception as e:
            QMessageBox.critical(self, tr(self.lang, "error"),
                                 tr(self.lang, "error_save_file", e=e))
            return
        tab.mark_saved(path)
        self.status_bar.showMessage(
            tr(self.lang, "status_saved", path=path), 3000
        )

    def _paste_as_markdown(self):
        tab = self.current_tab()
        if tab is None:
            return
        cb = QApplication.clipboard()
        mime = cb.mimeData()
        if mime and mime.hasHtml():
            try:
                md_text = html_to_markdown(mime.html())
                if md_text.strip():
                    tab.editor.textCursor().insertText(md_text)
                    self.status_bar.showMessage(
                        tr(self.lang, "status_pasted_md"), 2000
                    )
                    return
            except Exception as e:
                self.status_bar.showMessage(
                    tr(self.lang, "status_error", e=e), 3000
                )
        if mime and mime.hasText():
            tab.editor.textCursor().insertText(mime.text())

    # ------------------------------------------------------------------
    # Window closing
    # ------------------------------------------------------------------
    def closeEvent(self, event: QCloseEvent):
        for i in range(self.tabs.count()):
            tab = self.tabs.widget(i)
            if not self._maybe_save_changes(tab):
                event.ignore()
                return
        event.accept()

    # ------------------------------------------------------------------
    # Hotkeys (more reliable than QAction for Ctrl+Tab)
    # ------------------------------------------------------------------
    def keyPressEvent(self, event):
        mods = event.modifiers()
        key = event.key()
        if mods == Qt.KeyboardModifier.ControlModifier and key == Qt.Key.Key_Tab:
            self._next_tab(+1)
            return
        if (mods == (Qt.KeyboardModifier.ControlModifier | Qt.KeyboardModifier.ShiftModifier)
                and key == Qt.Key.Key_Tab):
            self._next_tab(-1)
            return
        super().keyPressEvent(event)

    # ------------------------------------------------------------------
    # Settings
    # ------------------------------------------------------------------
    def _open_settings(self):
        dialog = SettingsDialog(self, self.settings)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self.settings.update(dialog.get_settings())
            self.settings["language"] = self.lang
            save_settings(self.settings, self.pdf_settings)
            for i in range(self.tabs.count()):
                self.tabs.widget(i).update_preview()

    def _open_pdf_settings(self):
        dialog = PdfExportDialog(self, self.pdf_settings, self.lang)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self.pdf_settings = dialog.get_settings()
            save_settings(self.settings, self.pdf_settings)

    # ------------------------------------------------------------------
    # Markdown -> HTML conversion
    # ------------------------------------------------------------------
    def _convert_markdown_to_html(self, text: str) -> str:
        parts = re.split(r'(```.*?```)', text, flags=re.DOTALL)
        processed_parts = []
        for part in parts:
            if part.startswith("```"):
                processed_parts.append(part)
            else:
                part = re.sub(r'(?<!_)_(?!_)', r'\_', part)
                part = part.replace(r"\[", "\n$$").replace(r"\]", "$$\n")
                part = re.sub(r'(?m)^\s*\\\((.*?)\\\)\s*$', r'$$ \1 $$', part)
                part = part.replace(r"\(", "$").replace(r"\)", "$")
                processed_parts.append(part)
        text = "".join(processed_parts)

        md = markdown.Markdown(
            extensions=['pymdownx.arithmatex', 'fenced_code', 'codehilite', 'tables', 'toc'],
            extension_configs={
                'pymdownx.arithmatex': {'generic': True},
                'codehilite': {'guess_lang': False, 'css_class': 'highlight', 'noclasses': False, 'linenums': False}
            }
        )
        html = md.convert(text)
        html = re.sub(
            r'<p>\s*(<span class="arithmatex">.*?</span>)\s*</p>',
            r'<p style="text-align: center;">\1</p>',
            html, flags=re.DOTALL
        )
        return html

    def _wrap_html(self, body_html: str, for_print: bool = False) -> str:
        katex_css = _read_local_file("katex.min.css")
        katex_js = _read_local_file("katex.min.js")
        auto_render_js = _read_local_file(os.path.join("contrib", "auto-render.min.js"))
        pygments_css = HtmlFormatter(style="friendly").get_style_defs(".highlight")

        font_family = self.settings["font_family"]
        font_css = "'Segoe UI', Arial, sans-serif" if font_family == "system" else f"'{font_family}', serif"
        text_align = self.settings["text_align"]
        font_size = self.settings["font_size"]

        max_width_css = "100%" if for_print else f"{self.settings['max_width']}px"
        padding_css = "0" if for_print else "20px"
        margin_css = "0" if for_print else "0 auto"

        page_css = ""
        if for_print:
            ps = self.pdf_settings
            page_css = f"""
@page {{
    size: {ps['page_size']} {ps['orientation']};
    margin: {ps['margin_top']}mm {ps['margin_right']}mm {ps['margin_bottom']}mm {ps['margin_left']}mm;
"""
            if ps.get("page_numbers", True):
                page_css += """
    @bottom-center { content: counter(page); font-family: Arial, sans-serif; font-size: 10pt; color: #666; }
"""
            page_css += "}\n"

        return f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
{katex_css}
{pygments_css}
{page_css}

body {{
    font-family: {font_css};
    font-size: {font_size}px;
    line-height: 1.6;
    padding: {padding_css};
    max-width: {max_width_css};
    margin: {margin_css};
    color: #333;
    text-align: {text_align};
}}
pre {{
    background: #f6f8fa;
    padding: 12px;
    border-radius: 6px;
    overflow-x: auto;
    text-align: left;
}}
code {{
    background: #f0f0f0;
    padding: 2px 6px;
    border-radius: 3px;
    font-family: 'Consolas', 'Monaco', monospace;
}}
pre code {{
    background: none;
    padding: 0;
}}
blockquote {{ border-left: 4px solid #ccc; margin: 0; padding-left: 16px; color: #666; }}
table {{ border-collapse: collapse; width: 100%; margin: 16px 0; }}
th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
th {{ background: #f5f5f5; }}
img {{ max-width: 100%; height: auto; }}
.katex-display {{ display: block; text-align: center; margin: 1em 0; }}
.arithmatex {{ display: inline; }}
.arithmatex > .katex-display {{ display: block; text-align: center; margin: 1em 0; }}
</style>
<script>{katex_js}</script>
<script>{auto_render_js}</script>
</head>
<body>
{body_html}
<script>
  document.addEventListener("DOMContentLoaded", function() {{
    renderMathInElement(document.body, {{
      delimiters: [
        {{left: "$$", right: "$$", display: true}},
        {{left: "$", right: "$", display: false}},
        {{left: "\\\\(", right: "\\\\)", display: false}},
        {{left: "\\\\[", right: "\\\\]", display: true}}
      ],
      throwOnError: false
    }});
  }});
</script>
</body>
</html>
"""

    # ------------------------------------------------------------------
    # PDF
    # ------------------------------------------------------------------
    def _page_layout_from_settings(self) -> QPageLayout:
        ps = self.pdf_settings
        size_map = {
            "A4": QPageSize.PageSizeId.A4, "Letter": QPageSize.PageSizeId.Letter,
            "Legal": QPageSize.PageSizeId.Legal, "A3": QPageSize.PageSizeId.A3,
            "A5": QPageSize.PageSizeId.A5,
        }
        page_size = QPageSize(size_map.get(ps["page_size"], QPageSize.PageSizeId.A4))
        orientation = (
            QPageLayout.Orientation.Landscape
            if ps["orientation"] == "landscape"
            else QPageLayout.Orientation.Portrait
        )
        margins = QMarginsF(ps["margin_left"], ps["margin_top"], ps["margin_right"], ps["margin_bottom"])
        return QPageLayout(page_size, orientation, margins, QPageLayout.Unit.Millimeter)

    def _export_pdf(self):
        tab = self.current_tab()
        if tab is None or not tab.editor.toPlainText().strip():
            QMessageBox.warning(
                self, tr(self.lang, "export_empty_title"),
                tr(self.lang, "export_empty_text")
            )
            return
        dlg = PdfExportDialog(self, self.pdf_settings, self.lang)
        if dlg.exec() != QDialog.DialogCode.Accepted:
            return
        self.pdf_settings = dlg.get_settings()
        save_settings(self.settings, self.pdf_settings)

        body = self._convert_markdown_to_html(tab.editor.toPlainText())
        html = self._wrap_html(body, for_print=True)
        base_url = QUrl.fromLocalFile(KATEX_DIR + os.sep)

        self._printer_page = QWebEnginePage(tab.preview.page().profile(), self)
        self._printer_page.setHtml(html, base_url)

        def on_load_finished(ok):
            if not ok:
                QMessageBox.critical(
                    self, tr(self.lang, "error"),
                    tr(self.lang, "error_load_export")
                )
                self._printer_page.deleteLater()
                return
            QTimer.singleShot(500, lambda: self._render_pdf_preview(self._printer_page))

        self._printer_page.loadFinished.connect(on_load_finished)

    def _render_pdf_preview(self, page: QWebEnginePage):
        def on_pdf_ready(pdf_data: bytes):
            page.deleteLater()
            if not pdf_data:
                QMessageBox.critical(
                    self, tr(self.lang, "error"),
                    tr(self.lang, "error_generate_pdf")
                )
                return
            tab = self.current_tab()
            if tab and tab.current_file:
                suggested = os.path.splitext(os.path.basename(tab.current_file))[0] + ".pdf"
            else:
                suggested = "document.pdf"
            suggested = os.path.join(self._last_dir, suggested)
            dlg = PdfPreviewDialog(pdf_data, self, suggested, self.lang)
            if dlg.exec() == QDialog.DialogCode.Accepted and dlg.saved_path:
                self._last_dir = os.path.dirname(dlg.saved_path)
                self.settings["last_dir"] = self._last_dir
                save_settings(self.settings, self.pdf_settings)
                self.status_bar.showMessage(
                    tr(self.lang, "status_pdf_exported", path=dlg.saved_path), 4000
                )
                self._show_pdf_saved_dialog(dlg.saved_path)

        page_layout = self._page_layout_from_settings()
        page.printToPdf(on_pdf_ready, page_layout)

    def _show_pdf_saved_dialog(self, path: str):
        msg = QMessageBox(self)
        msg.setWindowTitle(tr(self.lang, "done_title"))
        msg.setIcon(QMessageBox.Icon.Information)
        msg.setText(tr(self.lang, "pdf_saved_text", path=path))
        show_btn = msg.addButton(
            tr(self.lang, "btn_show_in_folder"), QMessageBox.ButtonRole.ActionRole
        )
        ok_btn = msg.addButton(QMessageBox.StandardButton.Ok)
        msg.setDefaultButton(ok_btn)
        msg.exec()
        if msg.clickedButton() is show_btn:
            self._reveal_in_explorer(path)

    # ------------------------------------------------------------------
    # DOCX (Pandoc via pypandoc)
    # ------------------------------------------------------------------
    @staticmethod
    def _normalize_latex_for_pandoc(text: str) -> str:
        r"""
        Pandoc ожидает стандартные $...$ / $$...$$ для формул.
        MarkKISS допускает \[..\], \(..\) — приводим их к стандарту,
        не трогая содержимое fenced-блоков кода.
        """
        parts = re.split(r'(```.*?```)', text, flags=re.DOTALL)
        out = []
        for part in parts:
            if part.startswith("```"):
                out.append(part)
                continue
            # Блочные \[ ... \] -> $$ ... $$
            part = part.replace(r"\[", "$$").replace(r"\]", "$$")
            # Строчные \( ... \) -> $ ... $
            part = part.replace(r"\(", "$").replace(r"\)", "$")
            out.append(part)
        return "".join(out)

    def _export_docx(self):
        if not _HAS_PYPANDOC:
            QMessageBox.critical(
                self, tr(self.lang, "error"),
                tr(self.lang, "error_pypandoc_missing")
            )
            return

        tab = self.current_tab()
        if tab is None or not tab.editor.toPlainText().strip():
            QMessageBox.warning(
                self, tr(self.lang, "export_empty_title"),
                tr(self.lang, "export_empty_text")
            )
            return

        if tab.current_file:
            suggested = os.path.splitext(os.path.basename(tab.current_file))[0] + ".docx"
        else:
            suggested = "document.docx"

        start_path = os.path.join(self._last_dir, suggested)
        path, _ = QFileDialog.getSaveFileName(
            self, tr(self.lang, "save_docx_title"), start_path,
            "Word Document (*.docx)"
        )
        if not path:
            return
        self._last_dir = os.path.dirname(path)
        self.settings["last_dir"] = self._last_dir
        save_settings(self.settings, self.pdf_settings)

        md_text = self._normalize_latex_for_pandoc(tab.editor.toPlainText())
        
        try:
            pypandoc.convert_text(
                md_text,
                'docx',
                format='gfm',
                outputfile=path,
                extra_args=[
                    '--standalone',
                    '--syntax-highlighting=none',
                ],
            )
            
            apply_perfect_gost(path)
            
        except Exception as e:
            QMessageBox.critical(
                self, tr(self.lang, "error"),
                tr(self.lang, "error_export_docx", e=e)
            )
            return

        self.status_bar.showMessage(
            tr(self.lang, "status_docx_exported", path=path), 4000
        )
        self._show_docx_saved_dialog(path)

    def _show_docx_saved_dialog(self, path: str):
        msg = QMessageBox(self)
        msg.setWindowTitle(tr(self.lang, "docx_saved_title"))
        msg.setIcon(QMessageBox.Icon.Information)
        msg.setText(tr(self.lang, "docx_saved_text", path=path))
        show_btn = msg.addButton(
            tr(self.lang, "btn_show_in_folder"), QMessageBox.ButtonRole.ActionRole
        )
        ok_btn = msg.addButton(QMessageBox.StandardButton.Ok)
        msg.setDefaultButton(ok_btn)
        msg.exec()
        if msg.clickedButton() is show_btn:
            self._reveal_in_explorer(path)
    # ------------------------------------------------------------------
    # /DOCX
    # ------------------------------------------------------------------

    def _reveal_in_explorer(self, path: str):
        try:
            if sys.platform.startswith("win"):
                import subprocess
                subprocess.Popen(["explorer", "/select,", os.path.normpath(path)])
            elif sys.platform == "darwin":
                import subprocess
                subprocess.Popen(["open", "-R", path])
            else:
                import subprocess
                try:
                    subprocess.Popen([
                        "dbus-send", "--session", "--dest=org.freedesktop.FileManager1",
                        "--type=method_call", "/org/freedesktop/FileManager1",
                        "org.freedesktop.FileManager1.ShowItems",
                        f"array:string:file://{os.path.abspath(path)}", "string:"
                    ])
                except Exception:
                    subprocess.Popen(["xdg-open", os.path.dirname(path)])
        except Exception as e:
            QMessageBox.warning(
                self, tr(self.lang, "error"),
                tr(self.lang, "error_open_folder", e=e)
            )

    def _show_about(self):
        QMessageBox.about(
            self, tr(self.lang, "about_title"),
            tr(self.lang, "about_text", version=APP_VERSION)
        )


def main():
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    editor = MarkdownEditor()
    editor.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()