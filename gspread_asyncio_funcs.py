"""مولّد تلقائياً — مكتبة gspread_asyncio لـ APL.

مكتبة gspread_asyncio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gspread_asyncio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GSPREAD_ASYNCIO_FUNCS = {
    "جسبريد_اسينسيو_سبريدشيت": "gspread_asyncio.Spreadsheet",
    "جسبريد_اسينسيو_سبريدشيت_أضف_وركشيت": "gspread_asyncio.Spreadsheet.add_worksheet",
    "جسبريد_اسينسيو_سبريدشيت_احذف_بيرميسيونس": "gspread_asyncio.Spreadsheet.remove_permissions",
    "جسبريد_اسينسيو_سبريدشيت_اكسيبت_ونيرشيب": "gspread_asyncio.Spreadsheet.accept_ownership",
    "جسبريد_اسينسيو_سبريدشيت_باتش_حدّث": "gspread_asyncio.Spreadsheet.batch_update",
    "جسبريد_اسينسيو_سبريدشيت_ترانسفير_ونيرشيب": "gspread_asyncio.Spreadsheet.transfer_ownership",
    "جسبريد_اسينسيو_سبريدشيت_جلب_شيت_1": "gspread_asyncio.Spreadsheet.get_sheet1",
    "جسبريد_اسينسيو_سبريدشيت_جلب_وركشيت": "gspread_asyncio.Spreadsheet.get_worksheet",
    "جسبريد_اسينسيو_سبريدشيت_جلب_وركشيت_حسب_يد": "gspread_asyncio.Spreadsheet.get_worksheet_by_id",
    "جسبريد_اسينسيو_سبريدشيت_حدّث_تيتل": "gspread_asyncio.Spreadsheet.update_title",
    "جسبريد_اسينسيو_سبريدشيت_حدّث_تيميزون": "gspread_asyncio.Spreadsheet.update_timezone",
    "جسبريد_اسينسيو_سبريدشيت_حدّث_دريف_ميتاداتا": "gspread_asyncio.Spreadsheet.update_drive_metadata",
    "جسبريد_اسينسيو_سبريدشيت_حدّث_لغة": "gspread_asyncio.Spreadsheet.update_locale",
    "جسبريد_اسينسيو_سبريدشيت_دوبليكات_شيت": "gspread_asyncio.Spreadsheet.duplicate_sheet",
    "جسبريد_اسينسيو_سبريدشيت_ديل_وركشيت": "gspread_asyncio.Spreadsheet.del_worksheet",
    "جسبريد_اسينسيو_سبريدشيت_ديل_وركشيت_حسب_يد": "gspread_asyncio.Spreadsheet.del_worksheet_by_id",
    "جسبريد_اسينسيو_سبريدشيت_ريوردير_وركشيتس": "gspread_asyncio.Spreadsheet.reorder_worksheets",
    "جسبريد_اسينسيو_سبريدشيت_شار": "gspread_asyncio.Spreadsheet.share",
    "جسبريد_اسينسيو_سبريدشيت_فيتش_شيت_ميتاداتا": "gspread_asyncio.Spreadsheet.fetch_sheet_metadata",
    "جسبريد_اسينسيو_سبريدشيت_قائمة_بروتيكتيد_رانجيس": "gspread_asyncio.Spreadsheet.list_protected_ranges",
    "جسبريد_اسينسيو_سبريدشيت_قائمة_بيرميسيونس": "gspread_asyncio.Spreadsheet.list_permissions",
    "جسبريد_اسينسيو_سبريدشيت_قائمة_ناميد_رانجيس": "gspread_asyncio.Spreadsheet.list_named_ranges",
    "جسبريد_اسينسيو_سبريدشيت_قيم_ألحق": "gspread_asyncio.Spreadsheet.values_append",
    "جسبريد_اسينسيو_سبريدشيت_قيم_امسح": "gspread_asyncio.Spreadsheet.values_clear",
    "جسبريد_اسينسيو_سبريدشيت_قيم_باتش_امسح": "gspread_asyncio.Spreadsheet.values_batch_clear",
    "جسبريد_اسينسيو_سبريدشيت_قيم_باتش_جلب": "gspread_asyncio.Spreadsheet.values_batch_get",
    "جسبريد_اسينسيو_سبريدشيت_قيم_باتش_حدّث": "gspread_asyncio.Spreadsheet.values_batch_update",
    "جسبريد_اسينسيو_سبريدشيت_قيم_جلب": "gspread_asyncio.Spreadsheet.values_get",
    "جسبريد_اسينسيو_سبريدشيت_قيم_حدّث": "gspread_asyncio.Spreadsheet.values_update",
    "جسبريد_اسينسيو_سبريدشيت_ناميد_مدى": "gspread_asyncio.Spreadsheet.named_range",
    "جسبريد_اسينسيو_سبريدشيت_وركشيت": "gspread_asyncio.Spreadsheet.worksheet",
    "جسبريد_اسينسيو_سبريدشيت_وركشيتس": "gspread_asyncio.Spreadsheet.worksheets",
    "جسبريد_اسينسيو_سبريدشيت_يكسبورت": "gspread_asyncio.Spreadsheet.export",
    "جسبريد_اسينسيو_كلينت": "gspread_asyncio.Client",
    "جسبريد_اسينسيو_كلينت_أدرج_بيرميسيون": "gspread_asyncio.Client.insert_permission",
    "جسبريد_اسينسيو_كلينت_إنشاء": "gspread_asyncio.Client.create",
    "جسبريد_اسينسيو_كلينت_احذف_بيرميسيون": "gspread_asyncio.Client.remove_permission",
    "جسبريد_اسينسيو_كلينت_افتح": "gspread_asyncio.Client.open",
    "جسبريد_اسينسيو_كلينت_افتح_حسب_مفتاح": "gspread_asyncio.Client.open_by_key",
    "جسبريد_اسينسيو_كلينت_افتح_حسب_ورل": "gspread_asyncio.Client.open_by_url",
    "جسبريد_اسينسيو_كلينت_انسخ": "gspread_asyncio.Client.copy",
    "جسبريد_اسينسيو_كلينت_ديل_سبريدشيت": "gspread_asyncio.Client.del_spreadsheet",
    "جسبريد_اسينسيو_كلينت_قائمة_بيرميسيونس": "gspread_asyncio.Client.list_permissions",
    "جسبريد_اسينسيو_كلينت_لوجين": "gspread_asyncio.Client.login",
    "جسبريد_اسينسيو_كلينت_ماناجير": "gspread_asyncio.ClientManager",
    "جسبريد_اسينسيو_كلينت_ماناجير_اوثوريز": "gspread_asyncio.ClientManager.authorize",
    "جسبريد_اسينسيو_كلينت_ماناجير_تأخير": "gspread_asyncio.ClientManager.delay",
    "جسبريد_اسينسيو_كلينت_ماناجير_قبل_جسبريد_استدعاء": "gspread_asyncio.ClientManager.before_gspread_call",
    "جسبريد_اسينسيو_كلينت_ماناجير_هاندل_جسبريد_خطأ": "gspread_asyncio.ClientManager.handle_gspread_error",
    "جسبريد_اسينسيو_كلينت_ماناجير_هاندل_ريكويستس_خطأ": "gspread_asyncio.ClientManager.handle_requests_error",
    "جسبريد_اسينسيو_كلينت_وبينال": "gspread_asyncio.Client.openall",
    "جسبريد_اسينسيو_كلينت_يكسبورت": "gspread_asyncio.Client.export",
    "جسبريد_اسينسيو_كلينت_يمبورت_كسف": "gspread_asyncio.Client.import_csv",
    "جسبريد_اسينسيو_وركشيت": "gspread_asyncio.Worksheet",
    "جسبريد_اسينسيو_وركشيت_أدرج_رو": "gspread_asyncio.Worksheet.insert_row",
    "جسبريد_اسينسيو_وركشيت_أدرج_روس": "gspread_asyncio.Worksheet.insert_rows",
    "جسبريد_اسينسيو_وركشيت_أدرج_كولس": "gspread_asyncio.Worksheet.insert_cols",
    "جسبريد_اسينسيو_وركشيت_أدرج_نوت": "gspread_asyncio.Worksheet.insert_note",
    "جسبريد_اسينسيو_وركشيت_أدرج_نوتيس": "gspread_asyncio.Worksheet.insert_notes",
    "جسبريد_اسينسيو_وركشيت_أضف_بروتيكتيد_مدى": "gspread_asyncio.Worksheet.add_protected_range",
    "جسبريد_اسينسيو_وركشيت_أضف_ديمينسيون_جمّع_روس": "gspread_asyncio.Worksheet.add_dimension_group_rows",
    "جسبريد_اسينسيو_وركشيت_أضف_ديمينسيون_جمّع_كولومنس": "gspread_asyncio.Worksheet.add_dimension_group_columns",
    "جسبريد_اسينسيو_وركشيت_أضف_روس": "gspread_asyncio.Worksheet.add_rows",
    "جسبريد_اسينسيو_وركشيت_أضف_فاليداتيون": "gspread_asyncio.Worksheet.add_validation",
    "جسبريد_اسينسيو_وركشيت_أضف_كولس": "gspread_asyncio.Worksheet.add_cols",
    "جسبريد_اسينسيو_وركشيت_ألحق_رو": "gspread_asyncio.Worksheet.append_row",
    "جسبريد_اسينسيو_وركشيت_ألحق_روس": "gspread_asyncio.Worksheet.append_rows",
    "جسبريد_اسينسيو_وركشيت_احذف_بروتيكتيد_مدى": "gspread_asyncio.Worksheet.delete_protected_range",
    "جسبريد_اسينسيو_وركشيت_احذف_ديمينسيون": "gspread_asyncio.Worksheet.delete_dimension",
    "جسبريد_اسينسيو_وركشيت_احذف_ديمينسيون_جمّع_روس": "gspread_asyncio.Worksheet.delete_dimension_group_rows",
    "جسبريد_اسينسيو_وركشيت_احذف_ديمينسيون_جمّع_كولومنس": "gspread_asyncio.Worksheet.delete_dimension_group_columns",
    "جسبريد_اسينسيو_وركشيت_احذف_روس": "gspread_asyncio.Worksheet.delete_rows",
    "جسبريد_اسينسيو_وركشيت_احذف_كولومنس": "gspread_asyncio.Worksheet.delete_columns",
    "جسبريد_اسينسيو_وركشيت_احذف_ناميد_مدى": "gspread_asyncio.Worksheet.delete_named_range",
    "جسبريد_اسينسيو_وركشيت_اسيل": "gspread_asyncio.Worksheet.acell",
    "جسبريد_اسينسيو_وركشيت_امسح": "gspread_asyncio.Worksheet.clear",
    "جسبريد_اسينسيو_وركشيت_امسح_باسيك_صفّي": "gspread_asyncio.Worksheet.clear_basic_filter",
    "جسبريد_اسينسيو_وركشيت_امسح_تاب_كولور": "gspread_asyncio.Worksheet.clear_tab_color",
    "جسبريد_اسينسيو_وركشيت_امسح_نوت": "gspread_asyncio.Worksheet.clear_note",
    "جسبريد_اسينسيو_وركشيت_امسح_نوتيس": "gspread_asyncio.Worksheet.clear_notes",
    "جسبريد_اسينسيو_وركشيت_انسخ_إلى": "gspread_asyncio.Worksheet.copy_to",
    "جسبريد_اسينسيو_وركشيت_انسخ_مدى": "gspread_asyncio.Worksheet.copy_range",
    "جسبريد_اسينسيو_وركشيت_باتش_امسح": "gspread_asyncio.Worksheet.batch_clear",
    "جسبريد_اسينسيو_وركشيت_باتش_جلب": "gspread_asyncio.Worksheet.batch_get",
    "جسبريد_اسينسيو_وركشيت_باتش_حدّث": "gspread_asyncio.Worksheet.batch_update",
    "جسبريد_اسينسيو_وركشيت_باتش_فورمات": "gspread_asyncio.Worksheet.batch_format",
    "جسبريد_اسينسيو_وركشيت_باتش_ميرج": "gspread_asyncio.Worksheet.batch_merge",
    "جسبريد_اسينسيو_وركشيت_جد": "gspread_asyncio.Worksheet.find",
    "جسبريد_اسينسيو_وركشيت_جلب": "gspread_asyncio.Worksheet.get",
    "جسبريد_اسينسيو_وركشيت_جلب_تاب_كولور": "gspread_asyncio.Worksheet.get_tab_color",
    "جسبريد_اسينسيو_وركشيت_جلب_قيم": "gspread_asyncio.Worksheet.get_values",
    "جسبريد_اسينسيو_وركشيت_جلب_كل_ريكوردس": "gspread_asyncio.Worksheet.get_all_records",
    "جسبريد_اسينسيو_وركشيت_جلب_كل_سيلس": "gspread_asyncio.Worksheet.get_all_cells",
    "جسبريد_اسينسيو_وركشيت_جلب_نوت": "gspread_asyncio.Worksheet.get_note",
    "جسبريد_اسينسيو_وركشيت_جلب_نوتيس": "gspread_asyncio.Worksheet.get_notes",
    "جسبريد_اسينسيو_وركشيت_حدّث": "gspread_asyncio.Worksheet.update",
    "جسبريد_اسينسيو_وركشيت_حدّث_اسيل": "gspread_asyncio.Worksheet.update_acell",
    "جسبريد_اسينسيو_وركشيت_حدّث_تاب_كولور": "gspread_asyncio.Worksheet.update_tab_color",
    "جسبريد_اسينسيو_وركشيت_حدّث_تيتل": "gspread_asyncio.Worksheet.update_title",
    "جسبريد_اسينسيو_وركشيت_حدّث_سيل": "gspread_asyncio.Worksheet.update_cell",
    "جسبريد_اسينسيو_وركشيت_حدّث_سيلس": "gspread_asyncio.Worksheet.update_cells",
    "جسبريد_اسينسيو_وركشيت_حدّث_فهرس": "gspread_asyncio.Worksheet.update_index",
    "جسبريد_اسينسيو_وركشيت_حدّث_نوت": "gspread_asyncio.Worksheet.update_note",
    "جسبريد_اسينسيو_وركشيت_حدّث_نوتيس": "gspread_asyncio.Worksheet.update_notes",
    "جسبريد_اسينسيو_وركشيت_ديفين_ناميد_مدى": "gspread_asyncio.Worksheet.define_named_range",
    "جسبريد_اسينسيو_وركشيت_رتّب": "gspread_asyncio.Worksheet.sort",
    "جسبريد_اسينسيو_وركشيت_رو_قيم": "gspread_asyncio.Worksheet.row_values",
    "جسبريد_اسينسيو_وركشيت_روس_اوتو_ريسيز": "gspread_asyncio.Worksheet.rows_auto_resize",
    "جسبريد_اسينسيو_وركشيت_ريسيز": "gspread_asyncio.Worksheet.resize",
    "جسبريد_اسينسيو_وركشيت_سيل": "gspread_asyncio.Worksheet.cell",
    "جسبريد_اسينسيو_وركشيت_شو": "gspread_asyncio.Worksheet.show",
    "جسبريد_اسينسيو_وركشيت_شو_جريدلينيس": "gspread_asyncio.Worksheet.show_gridlines",
    "جسبريد_اسينسيو_وركشيت_ضبط_باسيك_صفّي": "gspread_asyncio.Worksheet.set_basic_filter",
    "جسبريد_اسينسيو_وركشيت_فريز": "gspread_asyncio.Worksheet.freeze",
    "جسبريد_اسينسيو_وركشيت_فورمات": "gspread_asyncio.Worksheet.format",
    "جسبريد_اسينسيو_وركشيت_فيندال": "gspread_asyncio.Worksheet.findall",
    "جسبريد_اسينسيو_وركشيت_قائمة_ديمينسيون_جمّع_روس": "gspread_asyncio.Worksheet.list_dimension_group_rows",
    "جسبريد_اسينسيو_وركشيت_قائمة_ديمينسيون_جمّع_كولومنس": "gspread_asyncio.Worksheet.list_dimension_group_columns",
    "جسبريد_اسينسيو_وركشيت_كوت_مدى": "gspread_asyncio.Worksheet.cut_range",
    "جسبريد_اسينسيو_وركشيت_كول_قيم": "gspread_asyncio.Worksheet.col_values",
    "جسبريد_اسينسيو_وركشيت_كولومنس_اوتو_ريسيز": "gspread_asyncio.Worksheet.columns_auto_resize",
    "جسبريد_اسينسيو_وركشيت_مدى": "gspread_asyncio.Worksheet.range",
    "جسبريد_اسينسيو_وركشيت_ميرج_سيلس": "gspread_asyncio.Worksheet.merge_cells",
    "جسبريد_اسينسيو_وركشيت_هيد": "gspread_asyncio.Worksheet.hide",
    "جسبريد_اسينسيو_وركشيت_هيد_جريدلينيس": "gspread_asyncio.Worksheet.hide_gridlines",
    "جسبريد_اسينسيو_وركشيت_هيد_روس": "gspread_asyncio.Worksheet.hide_rows",
    "جسبريد_اسينسيو_وركشيت_هيد_كولومنس": "gspread_asyncio.Worksheet.hide_columns",
    "جسبريد_اسينسيو_وركشيت_ونميرج_سيلس": "gspread_asyncio.Worksheet.unmerge_cells",
    "جسبريد_اسينسيو_وركشيت_ونهيد_روس": "gspread_asyncio.Worksheet.unhide_rows",
    "جسبريد_اسينسيو_وركشيت_ونهيد_كولومنس": "gspread_asyncio.Worksheet.unhide_columns",
    "جسبريد_اسينسيو_وركشيت_يكسباند": "gspread_asyncio.Worksheet.expand",
}

GSPREAD_ASYNCIO_CONSTS = {
    "جسبريد_اسينسيو_TYPE_تشيكينج": "gspread_asyncio.TYPE_CHECKING",
}

IMPORT_MODULES = ['gspread_asyncio']
IMPORT_CHECK = r"(?<![\w.])(?:gspread_asyncio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GSPREAD_ASYNCIO_HELP = [
    "# gspread_asyncio - مكتبة gspread_asyncio للغة APL",
]

_GSPREAD_ASYNCIO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gspread_asyncio_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GSPREAD_ASYNCIO_CONSTS:
        return GSPREAD_ASYNCIO_CONSTS[word]
    if word in GSPREAD_ASYNCIO_FUNCS:
        return GSPREAD_ASYNCIO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GSPREAD_ASYNCIO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GSPREAD_ASYNCIO_TOKEN.sub(_gspread_asyncio_replace, text)
