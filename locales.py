# locales.py

# ---------------------------------------------------------------------------
# Localization
# ---------------------------------------------------------------------------

LANGUAGES = [
    ("en", "English"),
    ("ru", "Русский"),
    ("ko", "한국어"),
    ("ja", "日本語"),
    ("zh_CN", "简体中文"),
    ("zh_TW", "繁體中文"),
    ("de", "Deutsch"),
    ("es", "Español"),
    ("fr", "Français"),
]

TRANSLATIONS = {
    "en": {
        "menu_file": "File",
        "menu_edit": "Edit",
        "menu_settings": "Settings",
        "menu_help": "Help",
        "menu_language": "Language",
        "action_new": "New document",
        "action_open": "Open...",
        "action_save": "Save",
        "action_save_as": "Save as...",
        "action_close_tab": "Close tab",
        "action_export_pdf": "Export to PDF...",
        # === DOCX ===
        "action_export_docx": "Export to DOCX...",
        "save_docx_title": "Save DOCX",
        "status_docx_exported": "DOCX exported: {path}",
        "error_export_docx": "Failed to export DOCX:\n{e}",
        "error_pypandoc_missing": (
            "DOCX export requires the 'pypandoc_binary' package.\n\n"
            "Install it with:\n    pip install pypandoc_binary"
        ),
        "docx_saved_title": "DOCX saved",
        "docx_saved_text": "DOCX saved:\n{path}",
        # === /DOCX ===
        "action_exit": "Exit",
        "action_undo": "Undo",
        "action_redo": "Redo",
        "action_paste_md": "Paste as Markdown (HTML → MD)",
        "action_next_tab": "Next tab",
        "action_prev_tab": "Previous tab",
        "action_text_settings": "Text settings...",
        "action_pdf_settings": "PDF settings...",
        "action_about": "About",
        "dialog_settings_title": "Editor settings",
        "label_font": "Font:",
        "font_system": "System (default)",
        "label_align": "Text alignment:",
        "align_left": "Left",
        "align_justify": "Justify",
        "align_center": "Center",
        "label_font_size": "Font size:",
        "label_text_width": "Text width:",
        "dialog_pdf_title": "PDF export settings",
        "group_page": "Page",
        "label_format": "Format:",
        "label_orientation": "Orientation:",
        "orient_portrait": "Portrait",
        "orient_landscape": "Landscape",
        "group_margins": "Margins (mm)",
        "label_margin_top": "Top:",
        "label_margin_bottom": "Bottom:",
        "label_margin_left": "Left:",
        "label_margin_right": "Right:",
        "check_page_numbers": "Number pages (centered at bottom)",
        "pdf_preview_title": "PDF preview — before saving",
        "btn_save": "Save...",
        "btn_cancel": "Cancel",
        "btn_ok": "OK",
        "save_pdf_title": "Save PDF",
        "error": "Error",
        "error_save_pdf": "Failed to save PDF:\n{e}",
        "error_open_file": "Failed to open file:\n{e}",
        "error_save_file": "Failed to save file:\n{e}",
        "error_load_export": "Failed to load document for export.",
        "error_generate_pdf": "Failed to generate PDF.",
        "error_open_folder": "Failed to open folder:\n{e}",
        "unsaved_title": "Unsaved changes",
        "unsaved_text": "“{name}” has unsaved changes.\nSave them?",
        "new_doc": "New document",
        "not_saved": "Not saved",
        "state_modified": "modified",
        "state_saved": "saved",
        "status_new_memory": "New document created (in memory)",
        "status_opened": "Opened: {path}",
        "status_saved": "Saved: {path}",
        "status_pasted_md": "Pasted as Markdown",
        "status_pdf_exported": "PDF exported: {path}",
        "status_error": "Error: {e}",
        "placeholder": "Type Markdown here...\n\nExample: # Heading\n\n$E = mc^2$",
        "preview_empty": "Start typing Markdown...",
        "preview_error": "Error: {e}",
        "export_empty_title": "Export",
        "export_empty_text": "Document is empty.",
        "done_title": "Done",
        "pdf_saved_text": "PDF saved:\n{path}",
        "btn_show_in_folder": "Show in folder",
        "about_title": "About",
        "about_text": (
            "MarkKISS v{version}\n\n"
            "• Works 100% offline and privately, independent of corporation servers and third-party tools\n"
            "• No databases, no AI tools, no other junk — just pure Markdown and LaTeX\n"
            "• Create, open, save Markdown files and export them to PDF and DOCX\n"
            "• Heuristic parsing of headings, formulas and code — paste AI answers from browser without hassle\n"
            "• Single scrollbar for both the markup language area and the preview\n"
            "• PDF preview before conversion\n"
            "• Tab management: Ctrl+T — new, Ctrl+W — close, Ctrl+Tab / Ctrl+Shift+Tab — switch\n"
            "• Dependencies: pip install markdownify beautifulsoup4 pygments markdown pymdown-extensions pypandoc_binary\n"
            "_______________________________________________________________________________________\n"
            "Created with the help of DeepSeek and the 'Keep It Simple, Stupid!' principle by a person "
            "who dug through gigabytes of junk software.\n"
            "Yours truly, Dharma485"
        ),
        "window_title": "{name} {version}",
        "window_title_doc": "{star}{name} — {app}",
        "language_names": {
            "en": "English", "ru": "Русский", "ko": "한국어", "ja": "日本語",
            "zh_CN": "简体中文", "zh_TW": "繁體中文", "de": "Deutsch",
            "es": "Español", "fr": "Français",
        },
    },
    "ru": {
        "menu_file": "Файл",
        "menu_edit": "Правка",
        "menu_settings": "Настройки",
        "menu_help": "Справка",
        "menu_language": "Язык",
        "action_new": "Новый документ",
        "action_open": "Открыть...",
        "action_save": "Сохранить",
        "action_save_as": "Сохранить как...",
        "action_close_tab": "Закрыть вкладку",
        "action_export_pdf": "Экспорт в PDF...",
        # === DOCX ===
        "action_export_docx": "Экспорт в DOCX...",
        "save_docx_title": "Сохранить DOCX",
        "status_docx_exported": "DOCX экспортирован: {path}",
        "error_export_docx": "Не удалось экспортировать DOCX:\n{e}",
        "error_pypandoc_missing": (
            "Для экспорта в DOCX требуется пакет 'pypandoc_binary'.\n\n"
            "Установите его:\n    pip install pypandoc_binary"
        ),
        "docx_saved_title": "DOCX сохранён",
        "docx_saved_text": "DOCX сохранён:\n{path}",
        # === /DOCX ===
        "action_exit": "Выход",
        "action_undo": "Отменить",
        "action_redo": "Повторить",
        "action_paste_md": "Вставить как Markdown (HTML → MD)",
        "action_next_tab": "Следующая вкладка",
        "action_prev_tab": "Предыдущая вкладка",
        "action_text_settings": "Параметры текста...",
        "action_pdf_settings": "Параметры PDF...",
        "action_about": "О редакторе",
        "dialog_settings_title": "Настройки редактора",
        "label_font": "Шрифт:",
        "font_system": "Системный (по умолчанию)",
        "label_align": "Выравнивание текста:",
        "align_left": "По левому краю",
        "align_justify": "По ширине (Justify)",
        "align_center": "По центру",
        "label_font_size": "Размер шрифта:",
        "label_text_width": "Ширина текста:",
        "dialog_pdf_title": "Параметры экспорта в PDF",
        "group_page": "Страница",
        "label_format": "Формат:",
        "label_orientation": "Ориентация:",
        "orient_portrait": "Книжная (портрет)",
        "orient_landscape": "Альбомная (ландшафт)",
        "group_margins": "Поля (мм)",
        "label_margin_top": "Верхнее:",
        "label_margin_bottom": "Нижнее:",
        "label_margin_left": "Левое:",
        "label_margin_right": "Правое:",
        "check_page_numbers": "Нумеровать страницы (по центру внизу)",
        "pdf_preview_title": "Предпросмотр PDF — перед сохранением",
        "btn_save": "Сохранить...",
        "btn_cancel": "Отмена",
        "btn_ok": "OK",
        "save_pdf_title": "Сохранить PDF",
        "error": "Ошибка",
        "error_save_pdf": "Не удалось сохранить PDF:\n{e}",
        "error_open_file": "Не удалось открыть файл:\n{e}",
        "error_save_file": "Не удалось сохранить файл:\n{e}",
        "error_load_export": "Не удалось загрузить документ для экспорта.",
        "error_generate_pdf": "Не удалось сгенерировать PDF.",
        "error_open_folder": "Не удалось открыть папку:\n{e}",
        "unsaved_title": "Несохранённые изменения",
        "unsaved_text": "«{name}» содержит несохранённые изменения.\nСохранить их?",
        "new_doc": "Новый документ",
        "not_saved": "Не сохранён",
        "state_modified": "изменён",
        "state_saved": "сохранён",
        "status_new_memory": "Создан новый документ (в памяти)",
        "status_opened": "Открыт: {path}",
        "status_saved": "Сохранено: {path}",
        "status_pasted_md": "Вставлено как Markdown",
        "status_pdf_exported": "PDF экспортирован: {path}",
        "status_error": "Ошибка: {e}",
        "placeholder": "Введите Markdown здесь...\n\nПример: # Заголовок\n\n$E = mc^2$",
        "preview_empty": "Начните вводить Markdown...",
        "preview_error": "Ошибка: {e}",
        "export_empty_title": "Экспорт",
        "export_empty_text": "Документ пуст.",
        "done_title": "Готово",
        "pdf_saved_text": "PDF сохранён:\n{path}",
        "btn_show_in_folder": "Показать в папке",
        "about_title": "О редакторе",
        "about_text": (
            "MarkKISS v{version}\n\n"
            "• Работает 100% автономно и приватно, независимо от серверов корпораций и сторонних инструментов\n"
            "• Не тянет за собой базы данных, AI-инструменты и прочий мусор — только чистый Markdown и LaTeX\n"
            "• Позволяет создавать, открывать, сохранять и экспортировать Markdown-файлы в PDF и DOCX\n"
            "• Эвристический парсинг заголовков, формул и кода — ответы ИИ вставляются из браузера без танцев с бубном\n"
            "• Единый ползунок прокрутки для области языка разметки и просмотра\n"
            "• Предпросмотр PDF перед конвертацией\n"
            "• Управление вкладками: Ctrl+T — новая, Ctrl+W — закрыть, Ctrl+Tab / Ctrl+Shift+Tab — переключение\n"
            "• Зависимости: pip install markdownify beautifulsoup4 pygments markdown pymdown-extensions pypandoc_binary\n"
            "_______________________________________________________________________________________\n"
            "Создано при помощи DeepSeek и принципа 'Keep It Simple, Stupid!' человеком, перерывшим гигабайты мусорного софта.\n"
            "Ваш покорный слуга, Dharma485"
        ),
        "window_title": "{name} {version} (100% Автономный / KaTeX)",
        "window_title_doc": "{star}{name} — {app}",
        "language_names": {
            "en": "English", "ru": "Русский", "ko": "한국어", "ja": "日本語",
            "zh_CN": "简体中文", "zh_TW": "繁體中文", "de": "Deutsch",
            "es": "Español", "fr": "Français",
        },
    },
    "ko": {
        "menu_file": "파일",
        "menu_edit": "편집",
        "menu_settings": "설정",
        "menu_help": "도움말",
        "menu_language": "언어",
        "action_new": "새 문서",
        "action_open": "열기...",
        "action_save": "저장",
        "action_save_as": "다른 이름으로 저장...",
        "action_close_tab": "탭 닫기",
        "action_export_pdf": "PDF로 내보내기...",
        # === DOCX ===
        "action_export_docx": "DOCX로 내보내기...",
        "save_docx_title": "DOCX 저장",
        "status_docx_exported": "DOCX 내보내기 완료: {path}",
        "error_export_docx": "DOCX를 내보내지 못했습니다:\n{e}",
        "error_pypandoc_missing": (
            "DOCX 내보내기에는 'pypandoc_binary' 패키지가 필요합니다.\n\n"
            "설치:\n    pip install pypandoc_binary"
        ),
        "docx_saved_title": "DOCX 저장됨",
        "docx_saved_text": "DOCX 저장됨:\n{path}",
        # === /DOCX ===
        "action_exit": "종료",
        "action_undo": "실행 취소",
        "action_redo": "다시 실행",
        "action_paste_md": "Markdown으로 붙여넣기 (HTML → MD)",
        "action_next_tab": "다음 탭",
        "action_prev_tab": "이전 탭",
        "action_text_settings": "텍스트 설정...",
        "action_pdf_settings": "PDF 설정...",
        "action_about": "정보",
        "dialog_settings_title": "편집기 설정",
        "label_font": "글꼴:",
        "font_system": "시스템 (기본값)",
        "label_align": "텍스트 정렬:",
        "align_left": "왼쪽",
        "align_justify": "양쪽 정렬",
        "align_center": "가운데",
        "label_font_size": "글꼴 크기:",
        "label_text_width": "텍스트 너비:",
        "dialog_pdf_title": "PDF 내보내기 설정",
        "group_page": "페이지",
        "label_format": "형식:",
        "label_orientation": "방향:",
        "orient_portrait": "세로",
        "orient_landscape": "가로",
        "group_margins": "여백 (mm)",
        "label_margin_top": "위:",
        "label_margin_bottom": "아래:",
        "label_margin_left": "왼쪽:",
        "label_margin_right": "오른쪽:",
        "check_page_numbers": "페이지 번호 매기기 (하단 중앙)",
        "pdf_preview_title": "PDF 미리보기 — 저장 전",
        "btn_save": "저장...",
        "btn_cancel": "취소",
        "btn_ok": "확인",
        "save_pdf_title": "PDF 저장",
        "error": "오류",
        "error_save_pdf": "PDF를 저장하지 못했습니다:\n{e}",
        "error_open_file": "파일을 열지 못했습니다:\n{e}",
        "error_save_file": "파일을 저장하지 못했습니다:\n{e}",
        "error_load_export": "내보내기용 문서를 불러오지 못했습니다.",
        "error_generate_pdf": "PDF를 생성하지 못했습니다.",
        "error_open_folder": "폴더를 열지 못했습니다:\n{e}",
        "unsaved_title": "저장되지 않은 변경사항",
        "unsaved_text": "«{name}»에 저장되지 않은 변경사항이 있습니다.\n저장하시겠습니까?",
        "new_doc": "새 문서",
        "not_saved": "저장되지 않음",
        "state_modified": "수정됨",
        "state_saved": "저장됨",
        "status_new_memory": "새 문서가 생성되었습니다 (메모리 내)",
        "status_opened": "열림: {path}",
        "status_saved": "저장됨: {path}",
        "status_pasted_md": "Markdown으로 붙여넣었습니다",
        "status_pdf_exported": "PDF 내보내기 완료: {path}",
        "status_error": "오류: {e}",
        "placeholder": "여기에 Markdown을 입력하세요...\n\n예: # 제목\n\n$E = mc^2$",
        "preview_empty": "Markdown 입력을 시작하세요...",
        "preview_error": "오류: {e}",
        "export_empty_title": "내보내기",
        "export_empty_text": "문서가 비어 있습니다.",
        "done_title": "완료",
        "pdf_saved_text": "PDF 저장됨:\n{path}",
        "btn_show_in_folder": "폴더에서 보기",
        "about_title": "정보",
        "about_text": (
            "MarkKISS v{version}\n\n"
            "• 100% 오프라인 및 비공개로 작동하며, 기업 서버나 타사 도구에 의존하지 않습니다\n"
            "• 데이터베이스, AI 도구 및 기타 불필요한 요소 없이 순수 Markdown과 LaTeX만 사용합니다\n"
            "• Markdown 파일을 생성, 열기, 저장하고 PDF 및 DOCX로 내보낼 수 있습니다\n"
            "• 제목, 수식, 코드의 휴리스틱 파싱 — 브라우저에서 AI 답변을 번거로움 없이 붙여넣기\n"
            "• 마크업 영역과 미리보기를 위한 단일 스크롤바\n"
            "• 변환 전 PDF 미리보기\n"
            "• 탭 관리: Ctrl+T — 새 탭, Ctrl+W — 닫기, Ctrl+Tab / Ctrl+Shift+Tab — 전환\n"
            "• 종속성: pip install markdownify beautifulsoup4 pygments markdown pymdown-extensions pypandoc_binary\n"
            "_______________________________________________________________________________________\n"
            "DeepSeek와 'Keep It Simple, Stupid!' 원칙의 도움으로, 기가바이트의 쓰레기 소프트웨어를 뒤진 사람이 만들었습니다.\n"
            "Dharma485 드림"
        ),
        "window_title": "{name} {version} (100% 오프라인 / KaTeX)",
        "window_title_doc": "{star}{name} — {app}",
        "language_names": {
            "en": "English", "ru": "Русский", "ko": "한국어", "ja": "日本語",
            "zh_CN": "简体中文", "zh_TW": "繁體中文", "de": "Deutsch",
            "es": "Español", "fr": "Français",
        },
    },
    "ja": {
        "menu_file": "ファイル",
        "menu_edit": "編集",
        "menu_settings": "設定",
        "menu_help": "ヘルプ",
        "menu_language": "言語",
        "action_new": "新規ドキュメント",
        "action_open": "開く...",
        "action_save": "保存",
        "action_save_as": "名前を付けて保存...",
        "action_close_tab": "タブを閉じる",
        "action_export_pdf": "PDFにエクスポート...",
        # === DOCX ===
        "action_export_docx": "DOCXにエクスポート...",
        "save_docx_title": "DOCXを保存",
        "status_docx_exported": "DOCXエクスポート完了: {path}",
        "error_export_docx": "DOCXのエクスポートに失敗しました:\n{e}",
        "error_pypandoc_missing": (
            "DOCXエクスポートには 'pypandoc_binary' パッケージが必要です。\n\n"
            "インストール:\n    pip install pypandoc_binary"
        ),
        "docx_saved_title": "DOCXを保存しました",
        "docx_saved_text": "DOCXを保存しました:\n{path}",
        # === /DOCX ===
        "action_exit": "終了",
        "action_undo": "元に戻す",
        "action_redo": "やり直す",
        "action_paste_md": "Markdownとして貼り付け (HTML → MD)",
        "action_next_tab": "次のタブ",
        "action_prev_tab": "前のタブ",
        "action_text_settings": "テキスト設定...",
        "action_pdf_settings": "PDF設定...",
        "action_about": "情報",
        "dialog_settings_title": "エディタ設定",
        "label_font": "フォント:",
        "font_system": "システム (デフォルト)",
        "label_align": "テキスト配置:",
        "align_left": "左揃え",
        "align_justify": "両端揃え",
        "align_center": "中央揃え",
        "label_font_size": "フォントサイズ:",
        "label_text_width": "テキスト幅:",
        "dialog_pdf_title": "PDFエクスポート設定",
        "group_page": "ページ",
        "label_format": "フォーマット:",
        "label_orientation": "向き:",
        "orient_portrait": "縦",
        "orient_landscape": "横",
        "group_margins": "余白 (mm)",
        "label_margin_top": "上:",
        "label_margin_bottom": "下:",
        "label_margin_left": "左:",
        "label_margin_right": "右:",
        "check_page_numbers": "ページ番号を付ける (下部中央)",
        "pdf_preview_title": "PDFプレビュー — 保存前",
        "btn_save": "保存...",
        "btn_cancel": "キャンセル",
        "btn_ok": "OK",
        "save_pdf_title": "PDFを保存",
        "error": "エラー",
        "error_save_pdf": "PDFの保存に失敗しました:\n{e}",
        "error_open_file": "ファイルを開けませんでした:\n{e}",
        "error_save_file": "ファイルの保存に失敗しました:\n{e}",
        "error_load_export": "エクスポート用ドキュメントの読み込みに失敗しました。",
        "error_generate_pdf": "PDFの生成に失敗しました。",
        "error_open_folder": "フォルダを開けませんでした:\n{e}",
        "unsaved_title": "未保存の変更",
        "unsaved_text": "「{name}」に未保存の変更があります。\n保存しますか?",
        "new_doc": "新規ドキュメント",
        "not_saved": "未保存",
        "state_modified": "変更済み",
        "state_saved": "保存済み",
        "status_new_memory": "新規ドキュメントを作成しました (メモリ内)",
        "status_opened": "開きました: {path}",
        "status_saved": "保存しました: {path}",
        "status_pasted_md": "Markdownとして貼り付けました",
        "status_pdf_exported": "PDFエクスポート完了: {path}",
        "status_error": "エラー: {e}",
        "placeholder": "ここにMarkdownを入力...\n\n例: # 見出し\n\n$E = mc^2$",
        "preview_empty": "Markdownの入力を開始してください...",
        "preview_error": "エラー: {e}",
        "export_empty_title": "エクスポート",
        "export_empty_text": "ドキュメントが空です。",
        "done_title": "完了",
        "pdf_saved_text": "PDFを保存しました:\n{path}",
        "btn_show_in_folder": "フォルダで表示",
        "about_title": "情報",
        "about_text": (
            "MarkKISS v{version}\n\n"
            "• 100%オフラインでプライベートに動作し、企業サーバーやサードパーティツールに依存しません\n"
            "• データベース、AIツール、その他の不要なものを含まず、純粋なMarkdownとLaTeXのみ\n"
            "• Markdownファイルの作成、開く、保存、PDF・DOCXへのエクスポートが可能\n"
            "• 見出し、数式、コードのヒューリスティック解析 — ブラウザからAIの回答を手間なく貼り付け\n"
            "• マークアップ領域とプレビュー用の単一スクロールバー\n"
            "• 変換前のPDFプレビュー\n"
            "• タブ管理: Ctrl+T — 新規、Ctrl+W — 閉じる、Ctrl+Tab / Ctrl+Shift+Tab — 切り替え\n"
            "• 依存関係: pip install markdownify beautifulsoup4 pygments markdown pymdown-extensions pypandoc_binary\n"
            "_______________________________________________________________________________________\n"
            "DeepSeekと「Keep It Simple, Stupid!」の原則の助けを借りて、ギガバイトの不要なソフトウェアを掘り下げた人が作成しました。\n"
            "Dharma485より"
        ),
        "window_title": "{name} {version} (100% オフライン / KaTeX)",
        "window_title_doc": "{star}{name} — {app}",
        "language_names": {
            "en": "English", "ru": "Русский", "ko": "한국어", "ja": "日本語",
            "zh_CN": "简体中文", "zh_TW": "繁體中文", "de": "Deutsch",
            "es": "Español", "fr": "Français",
        },
    },
    "zh_CN": {
        "menu_file": "文件",
        "menu_edit": "编辑",
        "menu_settings": "设置",
        "menu_help": "帮助",
        "menu_language": "语言",
        "action_new": "新建文档",
        "action_open": "打开...",
        "action_save": "保存",
        "action_save_as": "另存为...",
        "action_close_tab": "关闭标签页",
        "action_export_pdf": "导出为 PDF...",
        # === DOCX ===
        "action_export_docx": "导出为 DOCX...",
        "save_docx_title": "保存 DOCX",
        "status_docx_exported": "DOCX 已导出: {path}",
        "error_export_docx": "导出 DOCX 失败:\n{e}",
        "error_pypandoc_missing": (
            "DOCX 导出需要 'pypandoc_binary' 包。\n\n"
            "安装:\n    pip install pypandoc_binary"
        ),
        "docx_saved_title": "DOCX 已保存",
        "docx_saved_text": "DOCX 已保存:\n{path}",
        # === /DOCX ===
        "action_exit": "退出",
        "action_undo": "撤销",
        "action_redo": "重做",
        "action_paste_md": "粘贴为 Markdown (HTML → MD)",
        "action_next_tab": "下一个标签页",
        "action_prev_tab": "上一个标签页",
        "action_text_settings": "文本设置...",
        "action_pdf_settings": "PDF 设置...",
        "action_about": "关于",
        "dialog_settings_title": "编辑器设置",
        "label_font": "字体:",
        "font_system": "系统 (默认)",
        "label_align": "文本对齐:",
        "align_left": "左对齐",
        "align_justify": "两端对齐",
        "align_center": "居中",
        "label_font_size": "字体大小:",
        "label_text_width": "文本宽度:",
        "dialog_pdf_title": "PDF 导出设置",
        "group_page": "页面",
        "label_format": "格式:",
        "label_orientation": "方向:",
        "orient_portrait": "纵向",
        "orient_landscape": "横向",
        "group_margins": "页边距 (mm)",
        "label_margin_top": "上:",
        "label_margin_bottom": "下:",
        "label_margin_left": "左:",
        "label_margin_right": "右:",
        "check_page_numbers": "页码 (底部居中)",
        "pdf_preview_title": "PDF 预览 — 保存前",
        "btn_save": "保存...",
        "btn_cancel": "取消",
        "btn_ok": "确定",
        "save_pdf_title": "保存 PDF",
        "error": "错误",
        "error_save_pdf": "保存 PDF 失败:\n{e}",
        "error_open_file": "打开文件失败:\n{e}",
        "error_save_file": "保存文件失败:\n{e}",
        "error_load_export": "加载导出文档失败。",
        "error_generate_pdf": "生成 PDF 失败。",
        "error_open_folder": "打开文件夹失败:\n{e}",
        "unsaved_title": "未保存的更改",
        "unsaved_text": "“{name}” 有未保存的更改。\n是否保存?",
        "new_doc": "新建文档",
        "not_saved": "未保存",
        "state_modified": "已修改",
        "state_saved": "已保存",
        "status_new_memory": "已创建新文档 (内存中)",
        "status_opened": "已打开: {path}",
        "status_saved": "已保存: {path}",
        "status_pasted_md": "已粘贴为 Markdown",
        "status_pdf_exported": "PDF 已导出: {path}",
        "status_error": "错误: {e}",
        "placeholder": "在此输入 Markdown...\n\n示例: # 标题\n\n$E = mc^2$",
        "preview_empty": "开始输入 Markdown...",
        "preview_error": "错误: {e}",
        "export_empty_title": "导出",
        "export_empty_text": "文档为空。",
        "done_title": "完成",
        "pdf_saved_text": "PDF 已保存:\n{path}",
        "btn_show_in_folder": "在文件夹中显示",
        "about_title": "关于",
        "about_text": (
            "MarkKISS v{version}\n\n"
            "• 100% 离线私密运行，不依赖企业服务器和第三方工具\n"
            "• 无数据库、无 AI 工具、无其他杂项 — 只有纯 Markdown 和 LaTeX\n"
            "• 创建、打开、保存 Markdown 文件并导出为 PDF 和 DOCX\n"
            "• 标题、公式和代码的启发式解析 — 从浏览器粘贴 AI 答案毫不费力\n"
            "• 标记语言区域和预览共用一个滚动条\n"
            "• 转换前预览 PDF\n"
            "• 标签页管理: Ctrl+T — 新建, Ctrl+W — 关闭, Ctrl+Tab / Ctrl+Shift+Tab — 切换\n"
            "• 依赖: pip install markdownify beautifulsoup4 pygments markdown pymdown-extensions pypandoc_binary\n"
            "_______________________________________________________________________________________\n"
            "在 DeepSeek 和 'Keep It Simple, Stupid!' 原则的帮助下，由一位翻遍数 GB 垃圾软件的人创建。\n"
            "您忠实的 Dharma485"
        ),
        "window_title": "{name} {version} (100% 离线 / KaTeX)",
        "window_title_doc": "{star}{name} — {app}",
        "language_names": {
            "en": "English", "ru": "Русский", "ko": "한국어", "ja": "日本語",
            "zh_CN": "简体中文", "zh_TW": "繁體中文", "de": "Deutsch",
            "es": "Español", "fr": "Français",
        },
    },
    "zh_TW": {
        "menu_file": "檔案",
        "menu_edit": "編輯",
        "menu_settings": "設定",
        "menu_help": "說明",
        "menu_language": "語言",
        "action_new": "新增文件",
        "action_open": "開啟...",
        "action_save": "儲存",
        "action_save_as": "另存新檔...",
        "action_close_tab": "關閉分頁",
        "action_export_pdf": "匯出為 PDF...",
        # === DOCX ===
        "action_export_docx": "匯出為 DOCX...",
        "save_docx_title": "儲存 DOCX",
        "status_docx_exported": "DOCX 已匯出: {path}",
        "error_export_docx": "匯出 DOCX 失敗:\n{e}",
        "error_pypandoc_missing": (
            "DOCX 匯出需要 'pypandoc_binary' 套件。\n\n"
            "安裝:\n    pip install pypandoc_binary"
        ),
        "docx_saved_title": "DOCX 已儲存",
        "docx_saved_text": "DOCX 已儲存:\n{path}",
        # === /DOCX ===
        "action_exit": "結束",
        "action_undo": "復原",
        "action_redo": "重做",
        "action_paste_md": "貼上為 Markdown (HTML → MD)",
        "action_next_tab": "下一個分頁",
        "action_prev_tab": "上一個分頁",
        "action_text_settings": "文字設定...",
        "action_pdf_settings": "PDF 設定...",
        "action_about": "關於",
        "dialog_settings_title": "編輯器設定",
        "label_font": "字型:",
        "font_system": "系統 (預設)",
        "label_align": "文字對齊:",
        "align_left": "靠左對齊",
        "align_justify": "兩端對齊",
        "align_center": "置中",
        "label_font_size": "字型大小:",
        "label_text_width": "文字寬度:",
        "dialog_pdf_title": "PDF 匯出設定",
        "group_page": "頁面",
        "label_format": "格式:",
        "label_orientation": "方向:",
        "orient_portrait": "縱向",
        "orient_landscape": "橫向",
        "group_margins": "邊界 (mm)",
        "label_margin_top": "上:",
        "label_margin_bottom": "下:",
        "label_margin_left": "左:",
        "label_margin_right": "右:",
        "check_page_numbers": "頁碼 (底部置中)",
        "pdf_preview_title": "PDF 預覽 — 儲存前",
        "btn_save": "儲存...",
        "btn_cancel": "取消",
        "btn_ok": "確定",
        "save_pdf_title": "儲存 PDF",
        "error": "錯誤",
        "error_save_pdf": "儲存 PDF 失敗:\n{e}",
        "error_open_file": "開啟檔案失敗:\n{e}",
        "error_save_file": "儲存檔案失敗:\n{e}",
        "error_load_export": "載入匯出文件失敗。",
        "error_generate_pdf": "產生 PDF 失敗。",
        "error_open_folder": "開啟資料夾失敗:\n{e}",
        "unsaved_title": "未儲存的變更",
        "unsaved_text": "「{name}」有未儲存的變更。\n是否儲存?",
        "new_doc": "新增文件",
        "not_saved": "未儲存",
        "state_modified": "已修改",
        "state_saved": "已儲存",
        "status_new_memory": "已建立新文件 (記憶體中)",
        "status_opened": "已開啟: {path}",
        "status_saved": "已儲存: {path}",
        "status_pasted_md": "已貼上為 Markdown",
        "status_pdf_exported": "PDF 已匯出: {path}",
        "status_error": "錯誤: {e}",
        "placeholder": "在此輸入 Markdown...\n\n範例: # 標題\n\n$E = mc^2$",
        "preview_empty": "開始輸入 Markdown...",
        "preview_error": "錯誤: {e}",
        "export_empty_title": "匯出",
        "export_empty_text": "文件為空。",
        "done_title": "完成",
        "pdf_saved_text": "PDF 已儲存:\n{path}",
        "btn_show_in_folder": "在資料夾中顯示",
        "about_title": "關於",
        "about_text": (
            "MarkKISS v{version}\n\n"
            "• 100% 離線私密執行，不依賴企業伺服器和第三方工具\n"
            "• 無資料庫、無 AI 工具、無其他雜項 — 只有純 Markdown 和 LaTeX\n"
            "• 建立、開啟、儲存 Markdown 檔案並匯出為 PDF 和 DOCX\n"
            "• 標題、公式和程式碼的啟發式解析 — 從瀏覽器貼上 AI 回答毫不費力\n"
            "• 標記語言區域和預覽共用一個捲軸\n"
            "• 轉換前預覽 PDF\n"
            "• 分頁管理: Ctrl+T — 新增, Ctrl+W — 關閉, Ctrl+Tab / Ctrl+Shift+Tab — 切換\n"
            "• 相依性: pip install markdownify beautifulsoup4 pygments markdown pymdown-extensions pypandoc_binary\n"
            "_______________________________________________________________________________________\n"
            "在 DeepSeek 和 'Keep It Simple, Stupid!' 原則的幫助下，由一位翻遍數 GB 垃圾軟體的人建立。\n"
            "您忠實的 Dharma485"
        ),
        "window_title": "{name} {version} (100% 離線 / KaTeX)",
        "window_title_doc": "{star}{name} — {app}",
        "language_names": {
            "en": "English", "ru": "Русский", "ko": "한국어", "ja": "日本語",
            "zh_CN": "简体中文", "zh_TW": "繁體中文", "de": "Deutsch",
            "es": "Español", "fr": "Français",
        },
    },
    "de": {
        "menu_file": "Datei",
        "menu_edit": "Bearbeiten",
        "menu_settings": "Einstellungen",
        "menu_help": "Hilfe",
        "menu_language": "Sprache",
        "action_new": "Neues Dokument",
        "action_open": "Öffnen...",
        "action_save": "Speichern",
        "action_save_as": "Speichern unter...",
        "action_close_tab": "Tab schließen",
        "action_export_pdf": "Als PDF exportieren...",
        # === DOCX ===
        "action_export_docx": "Als DOCX exportieren...",
        "save_docx_title": "DOCX speichern",
        "status_docx_exported": "DOCX exportiert: {path}",
        "error_export_docx": "DOCX konnte nicht exportiert werden:\n{e}",
        "error_pypandoc_missing": (
            "Für den DOCX-Export wird das Paket 'pypandoc_binary' benötigt.\n\n"
            "Installation:\n    pip install pypandoc_binary"
        ),
        "docx_saved_title": "DOCX gespeichert",
        "docx_saved_text": "DOCX gespeichert:\n{path}",
        # === /DOCX ===
        "action_exit": "Beenden",
        "action_undo": "Rückgängig",
        "action_redo": "Wiederholen",
        "action_paste_md": "Als Markdown einfügen (HTML → MD)",
        "action_next_tab": "Nächster Tab",
        "action_prev_tab": "Vorheriger Tab",
        "action_text_settings": "Texteinstellungen...",
        "action_pdf_settings": "PDF-Einstellungen...",
        "action_about": "Info",
        "dialog_settings_title": "Editor-Einstellungen",
        "label_font": "Schriftart:",
        "font_system": "System (Standard)",
        "label_align": "Textausrichtung:",
        "align_left": "Linksbündig",
        "align_justify": "Blocksatz",
        "align_center": "Zentriert",
        "label_font_size": "Schriftgröße:",
        "label_text_width": "Textbreite:",
        "dialog_pdf_title": "PDF-Export-Einstellungen",
        "group_page": "Seite",
        "label_format": "Format:",
        "label_orientation": "Ausrichtung:",
        "orient_portrait": "Hochformat",
        "orient_landscape": "Querformat",
        "group_margins": "Ränder (mm)",
        "label_margin_top": "Oben:",
        "label_margin_bottom": "Unten:",
        "label_margin_left": "Links:",
        "label_margin_right": "Rechts:",
        "check_page_numbers": "Seiten nummerieren (unten zentriert)",
        "pdf_preview_title": "PDF-Vorschau — vor dem Speichern",
        "btn_save": "Speichern...",
        "btn_cancel": "Abbrechen",
        "btn_ok": "OK",
        "save_pdf_title": "PDF speichern",
        "error": "Fehler",
        "error_save_pdf": "PDF konnte nicht gespeichert werden:\n{e}",
        "error_open_file": "Datei konnte nicht geöffnet werden:\n{e}",
        "error_save_file": "Datei konnte nicht gespeichert werden:\n{e}",
        "error_load_export": "Dokument für den Export konnte nicht geladen werden.",
        "error_generate_pdf": "PDF konnte nicht generiert werden.",
        "error_open_folder": "Ordner konnte nicht geöffnet werden:\n{e}",
        "unsaved_title": "Ungespeicherte Änderungen",
        "unsaved_text": "„{name}“ hat ungespeicherte Änderungen.\nSpeichern?",
        "new_doc": "Neues Dokument",
        "not_saved": "Nicht gespeichert",
        "state_modified": "geändert",
        "state_saved": "gespeichert",
        "status_new_memory": "Neues Dokument erstellt (im Speicher)",
        "status_opened": "Geöffnet: {path}",
        "status_saved": "Gespeichert: {path}",
        "status_pasted_md": "Als Markdown eingefügt",
        "status_pdf_exported": "PDF exportiert: {path}",
        "status_error": "Fehler: {e}",
        "placeholder": "Markdown hier eingeben...\n\nBeispiel: # Überschrift\n\n$E = mc^2$",
        "preview_empty": "Beginnen Sie mit der Eingabe von Markdown...",
        "preview_error": "Fehler: {e}",
        "export_empty_title": "Export",
        "export_empty_text": "Dokument ist leer.",
        "done_title": "Fertig",
        "pdf_saved_text": "PDF gespeichert:\n{path}",
        "btn_show_in_folder": "Im Ordner anzeigen",
        "about_title": "Info",
        "about_text": (
            "MarkKISS v{version}\n\n"
            "• Funktioniert 100% offline und privat, unabhängig von Unternehmensservern und Drittanbieter-Tools\n"
            "• Keine Datenbanken, keine KI-Tools, kein anderer Müll — nur reines Markdown und LaTeX\n"
            "• Markdown-Dateien erstellen, öffnen, speichern und als PDF und DOCX exportieren\n"
            "• Heuristische Analyse von Überschriften, Formeln und Code — KI-Antworten aus dem Browser problemlos einfügen\n"
            "• Ein einziger Scrollbalken für Markup-Bereich und Vorschau\n"
            "• PDF-Vorschau vor der Konvertierung\n"
            "• Tab-Verwaltung: Ctrl+T — neu, Ctrl+W — schließen, Ctrl+Tab / Ctrl+Shift+Tab — wechseln\n"
            "• Abhängigkeiten: pip install markdownify beautifulsoup4 pygments markdown pymdown-extensions pypandoc_binary\n"
            "_______________________________________________________________________________________\n"
            "Erstellt mit Hilfe von DeepSeek und dem Prinzip 'Keep It Simple, Stupid!' von einer Person, "
            "die Gigabytes an Müllsoftware durchwühlt hat.\n"
            "Ihr ergebener Dharma485"
        ),
        "window_title": "{name} {version} (100% Offline / KaTeX)",
        "window_title_doc": "{star}{name} — {app}",
        "language_names": {
            "en": "English", "ru": "Русский", "ko": "한국어", "ja": "日本語",
            "zh_CN": "简体中文", "zh_TW": "繁體中文", "de": "Deutsch",
            "es": "Español", "fr": "Français",
        },
    },
    "es": {
        "menu_file": "Archivo",
        "menu_edit": "Edición",
        "menu_settings": "Configuración",
        "menu_help": "Ayuda",
        "menu_language": "Idioma",
        "action_new": "Nuevo documento",
        "action_open": "Abrir...",
        "action_save": "Guardar",
        "action_save_as": "Guardar como...",
        "action_close_tab": "Cerrar pestaña",
        "action_export_pdf": "Exportar a PDF...",
        # === DOCX ===
        "action_export_docx": "Exportar a DOCX...",
        "save_docx_title": "Guardar DOCX",
        "status_docx_exported": "DOCX exportado: {path}",
        "error_export_docx": "No se pudo exportar el DOCX:\n{e}",
        "error_pypandoc_missing": (
            "La exportación a DOCX requiere el paquete 'pypandoc_binary'.\n\n"
            "Instalación:\n    pip install pypandoc_binary"
        ),
        "docx_saved_title": "DOCX guardado",
        "docx_saved_text": "DOCX guardado:\n{path}",
        # === /DOCX ===
        "action_exit": "Salir",
        "action_undo": "Deshacer",
        "action_redo": "Rehacer",
        "action_paste_md": "Pegar como Markdown (HTML → MD)",
        "action_next_tab": "Siguiente pestaña",
        "action_prev_tab": "Pestaña anterior",
        "action_text_settings": "Configuración de texto...",
        "action_pdf_settings": "Configuración de PDF...",
        "action_about": "Acerca de",
        "dialog_settings_title": "Configuración del editor",
        "label_font": "Fuente:",
        "font_system": "Sistema (predeterminada)",
        "label_align": "Alineación del texto:",
        "align_left": "Izquierda",
        "align_justify": "Justificado",
        "align_center": "Centrado",
        "label_font_size": "Tamaño de fuente:",
        "label_text_width": "Ancho del texto:",
        "dialog_pdf_title": "Configuración de exportación a PDF",
        "group_page": "Página",
        "label_format": "Formato:",
        "label_orientation": "Orientación:",
        "orient_portrait": "Vertical",
        "orient_landscape": "Horizontal",
        "group_margins": "Márgenes (mm)",
        "label_margin_top": "Superior:",
        "label_margin_bottom": "Inferior:",
        "label_margin_left": "Izquierdo:",
        "label_margin_right": "Derecho:",
        "check_page_numbers": "Numerar páginas (centrado abajo)",
        "pdf_preview_title": "Vista previa de PDF — antes de guardar",
        "btn_save": "Guardar...",
        "btn_cancel": "Cancelar",
        "btn_ok": "Aceptar",
        "save_pdf_title": "Guardar PDF",
        "error": "Error",
        "error_save_pdf": "No se pudo guardar el PDF:\n{e}",
        "error_open_file": "No se pudo abrir el archivo:\n{e}",
        "error_save_file": "No se pudo guardar el archivo:\n{e}",
        "error_load_export": "No se pudo cargar el documento para exportar.",
        "error_generate_pdf": "No se pudo generar el PDF.",
        "error_open_folder": "No se pudo abrir la carpeta:\n{e}",
        "unsaved_title": "Cambios sin guardar",
        "unsaved_text": "«{name}» tiene cambios sin guardar.\n¿Guardarlos?",
        "new_doc": "Nuevo documento",
        "not_saved": "Sin guardar",
        "state_modified": "modificado",
        "state_saved": "guardado",
        "status_new_memory": "Nuevo documento creado (en memoria)",
        "status_opened": "Abierto: {path}",
        "status_saved": "Guardado: {path}",
        "status_pasted_md": "Pegado como Markdown",
        "status_pdf_exported": "PDF exportado: {path}",
        "status_error": "Error: {e}",
        "placeholder": "Escriba Markdown aquí...\n\nEjemplo: # Encabezado\n\n$E = mc^2$",
        "preview_empty": "Empiece a escribir Markdown...",
        "preview_error": "Error: {e}",
        "export_empty_title": "Exportar",
        "export_empty_text": "El documento está vacío.",
        "done_title": "Hecho",
        "pdf_saved_text": "PDF guardado:\n{path}",
        "btn_show_in_folder": "Mostrar en carpeta",
        "about_title": "Acerca de",
        "about_text": (
            "MarkKISS v{version}\n\n"
            "• Funciona 100% offline y de forma privada, independiente de servidores corporativos y herramientas de terceros\n"
            "• Sin bases de datos, sin herramientas de IA, sin otra basura — solo Markdown puro y LaTeX\n"
            "• Crear, abrir, guardar archivos Markdown y exportarlos a PDF y DOCX\n"
            "• Análisis heurístico de encabezados, fórmulas y código — pegue respuestas de IA desde el navegador sin complicaciones\n"
            "• Una sola barra de desplazamiento para el área de marcado y la vista previa\n"
            "• Vista previa de PDF antes de la conversión\n"
            "• Gestión de pestañas: Ctrl+T — nueva, Ctrl+W — cerrar, Ctrl+Tab / Ctrl+Shift+Tab — cambiar\n"
            "• Dependencias: pip install markdownify beautifulsoup4 pygments markdown pymdown-extensions pypandoc_binary\n"
            "_______________________________________________________________________________________\n"
            "Creado con la ayuda de DeepSeek y el principio 'Keep It Simple, Stupid!' por una persona "
            "que ha rebuscado en gigabytes de software basura.\n"
            "Su servidor, Dharma485"
        ),
        "window_title": "{name} {version} (100% Offline / KaTeX)",
        "window_title_doc": "{star}{name} — {app}",
        "language_names": {
            "en": "English", "ru": "Русский", "ko": "한국어", "ja": "日本語",
            "zh_CN": "简体中文", "zh_TW": "繁體中文", "de": "Deutsch",
            "es": "Español", "fr": "Français",
        },
    },
    "fr": {
        "menu_file": "Fichier",
        "menu_edit": "Édition",
        "menu_settings": "Paramètres",
        "menu_help": "Aide",
        "menu_language": "Langue",
        "action_new": "Nouveau document",
        "action_open": "Ouvrir...",
        "action_save": "Enregistrer",
        "action_save_as": "Enregistrer sous...",
        "action_close_tab": "Fermer l'onglet",
        "action_export_pdf": "Exporter en PDF...",
        # === DOCX ===
        "action_export_docx": "Exporter en DOCX...",
        "save_docx_title": "Enregistrer le DOCX",
        "status_docx_exported": "DOCX exporté: {path}",
        "error_export_docx": "Échec de l'export DOCX:\n{e}",
        "error_pypandoc_missing": (
            "L'export DOCX nécessite le paquet 'pypandoc_binary'.\n\n"
            "Installation:\n    pip install pypandoc_binary"
        ),
        "docx_saved_title": "DOCX enregistré",
        "docx_saved_text": "DOCX enregistré:\n{path}",
        # === /DOCX ===
        "action_exit": "Quitter",
        "action_undo": "Annuler",
        "action_redo": "Rétablir",
        "action_paste_md": "Coller en Markdown (HTML → MD)",
        "action_next_tab": "Onglet suivant",
        "action_prev_tab": "Onglet précédent",
        "action_text_settings": "Paramètres du texte...",
        "action_pdf_settings": "Paramètres PDF...",
        "action_about": "À propos",
        "dialog_settings_title": "Paramètres de l'éditeur",
        "label_font": "Police:",
        "font_system": "Système (par défaut)",
        "label_align": "Alignement du texte:",
        "align_left": "Gauche",
        "align_justify": "Justifié",
        "align_center": "Centré",
        "label_font_size": "Taille de police:",
        "label_text_width": "Largeur du texte:",
        "dialog_pdf_title": "Paramètres d'export PDF",
        "group_page": "Page",
        "label_format": "Format:",
        "label_orientation": "Orientation:",
        "orient_portrait": "Portrait",
        "orient_landscape": "Paysage",
        "group_margins": "Marges (mm)",
        "label_margin_top": "Haut:",
        "label_margin_bottom": "Bas:",
        "label_margin_left": "Gauche:",
        "label_margin_right": "Droite:",
        "check_page_numbers": "Numéroter les pages (centré en bas)",
        "pdf_preview_title": "Aperçu PDF — avant enregistrement",
        "btn_save": "Enregistrer...",
        "btn_cancel": "Annuler",
        "btn_ok": "OK",
        "save_pdf_title": "Enregistrer le PDF",
        "error": "Erreur",
        "error_save_pdf": "Échec de l'enregistrement du PDF:\n{e}",
        "error_open_file": "Échec de l'ouverture du fichier:\n{e}",
        "error_save_file": "Échec de l'enregistrement du fichier:\n{e}",
        "error_load_export": "Échec du chargement du document pour l'export.",
        "error_generate_pdf": "Échec de la génération du PDF.",
        "error_open_folder": "Échec de l'ouverture du dossier:\n{e}",
        "unsaved_title": "Modifications non enregistrées",
        "unsaved_text": "« {name} » contient des modifications non enregistrées.\nLes enregistrer?",
        "new_doc": "Nouveau document",
        "not_saved": "Non enregistré",
        "state_modified": "modifié",
        "state_saved": "enregistré",
        "status_new_memory": "Nouveau document créé (en mémoire)",
        "status_opened": "Ouvert: {path}",
        "status_saved": "Enregistré: {path}",
        "status_pasted_md": "Collé en Markdown",
        "status_pdf_exported": "PDF exporté: {path}",
        "status_error": "Erreur: {e}",
        "placeholder": "Saisissez le Markdown ici...\n\nExemple: # Titre\n\n$E = mc^2$",
        "preview_empty": "Commencez à saisir du Markdown...",
        "preview_error": "Erreur: {e}",
        "export_empty_title": "Export",
        "export_empty_text": "Le document est vide.",
        "done_title": "Terminé",
        "pdf_saved_text": "PDF enregistré:\n{path}",
        "btn_show_in_folder": "Afficher dans le dossier",
        "about_title": "À propos",
        "about_text": (
            "MarkKISS v{version}\n\n"
            "• Fonctionne 100% hors ligne et en privé, indépendamment des serveurs d'entreprise et des outils tiers\n"
            "• Pas de bases de données, pas d'outils d'IA, pas d'autres déchets — uniquement du Markdown pur et du LaTeX\n"
            "• Créer, ouvrir, enregistrer des fichiers Markdown et les exporter en PDF et DOCX\n"
            "• Analyse heuristique des titres, formules et code — collez les réponses d'IA depuis le navigateur sans difficulté\n"
            "• Une seule barre de défilement pour la zone de balisage et l'aperçu\n"
            "• Aperçu PDF avant conversion\n"
            "• Gestion des onglets: Ctrl+T — nouveau, Ctrl+W — fermer, Ctrl+Tab / Ctrl+Shift+Tab — changer\n"
            "• Dépendances: pip install markdownify beautifulsoup4 pygments markdown pymdown-extensions pypandoc_binary\n"
            "_______________________________________________________________________________________\n"
            "Créé avec l'aide de DeepSeek et du principe 'Keep It Simple, Stupid!' par une personne "
            "qui a fouillé des gigaoctets de logiciels indésirables.\n"
            "Votre serviteur, Dharma485"
        ),
        "window_title": "{name} {version} (100% Hors ligne / KaTeX)",
        "window_title_doc": "{star}{name} — {app}",
        "language_names": {
            "en": "English", "ru": "Русский", "ko": "한국어", "ja": "日本語",
            "zh_CN": "简体中文", "zh_TW": "繁體中文", "de": "Deutsch",
            "es": "Español", "fr": "Français",
        },
    },
}


def get_translations(lang):
    return TRANSLATIONS.get(lang, TRANSLATIONS["en"])


def tr(lang, key, **kwargs):
    t = get_translations(lang)
    s = t.get(key, TRANSLATIONS["en"].get(key, key))
    if kwargs:
        return s.format(**kwargs)
    return s

