"""مولّد تلقائياً — مكتبة embedded_postgres لـ APL.

مكتبة embedded_postgres للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية embedded_postgres، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EMBEDDED_POSTGRES_FUNCS = {
    "يمبيديد_بوستجريس_بوستجريس_سيرفير_بوستجريس_سيرفير": "embedded_postgres.postgres_server.PostgresServer",
    "يمبيديد_بوستجريس_بوستجريس_سيرفير_بوستجريس_سيرفير_بسقل": "embedded_postgres.postgres_server.PostgresServer.psql",
    "يمبيديد_بوستجريس_بوستجريس_سيرفير_بوستجريس_سيرفير_جلب_بوستماستير_معلومات": "embedded_postgres.postgres_server.PostgresServer.get_postmaster_info",
    "يمبيديد_بوستجريس_بوستجريس_سيرفير_بوستجريس_سيرفير_جلب_بيد": "embedded_postgres.postgres_server.PostgresServer.get_pid",
    "يمبيديد_بوستجريس_بوستجريس_سيرفير_بوستجريس_سيرفير_جلب_وري": "embedded_postgres.postgres_server.PostgresServer.get_uri",
    "يمبيديد_بوستجريس_بوستجريس_سيرفير_بوستجريس_سيرفير_كلينوب": "embedded_postgres.postgres_server.PostgresServer.cleanup",
    "يمبيديد_بوستجريس_بوستجريس_سيرفير_بوستجريس_سيرفير_ينسور_بجداتا_ينيتيد": "embedded_postgres.postgres_server.PostgresServer.ensure_pgdata_inited",
    "يمبيديد_بوستجريس_بوستجريس_سيرفير_بوستجريس_سيرفير_ينسور_بوستجريس_رونينج": "embedded_postgres.postgres_server.PostgresServer.ensure_postgres_running",
    "يمبيديد_بوستجريس_بوستجريس_سيرفير_جلب_سيرفير": "embedded_postgres.postgres_server.get_server",
    "يمبيديد_بوستجريس_وتيلس_بروسيس_هل_رونينج": "embedded_postgres.utils.process_is_running",
    "يمبيديد_بوستجريس_وتيلس_بوستماستير_معلومات": "embedded_postgres.utils.PostmasterInfo",
    "يمبيديد_بوستجريس_وتيلس_بوستماستير_معلومات_اقرأ_فروم_بجداتا": "embedded_postgres.utils.PostmasterInfo.read_from_pgdata",
    "يمبيديد_بوستجريس_وتيلس_بوستماستير_معلومات_جلب_وري": "embedded_postgres.utils.PostmasterInfo.get_uri",
    "يمبيديد_بوستجريس_وتيلس_بوستماستير_معلومات_هل_رونينج": "embedded_postgres.utils.PostmasterInfo.is_running",
    "يمبيديد_بوستجريس_وتيلس_جد_سويتابل_بورت": "embedded_postgres.utils.find_suitable_port",
    "يمبيديد_بوستجريس_وتيلس_جد_سويتابل_سوكيت_دير": "embedded_postgres.utils.find_suitable_socket_dir",
    "يمبيديد_بوستجريس_وتيلس_ديسك_قائمة": "embedded_postgres.utils.DiskList",
    "يمبيديد_بوستجريس_وتيلس_ديسك_قائمة_بوت": "embedded_postgres.utils.DiskList.put",
    "يمبيديد_بوستجريس_وتيلس_ديسك_قائمة_جلب": "embedded_postgres.utils.DiskList.get",
    "يمبيديد_بوستجريس_وتيلس_ديسك_قائمة_جلب_اند_أضف": "embedded_postgres.utils.DiskList.get_and_add",
    "يمبيديد_بوستجريس_وتيلس_ديسك_قائمة_جلب_اند_احذف": "embedded_postgres.utils.DiskList.get_and_remove",
    "يمبيديد_بوستجريس_وتيلس_سوكيت_اسم_طول_وك": "embedded_postgres.utils.socket_name_length_ok",
    "يمبيديد_بوستجريس_وتيلس_ينسور_بريفيكس_بيرميسيونس": "embedded_postgres.utils.ensure_prefix_permissions",
    "يمبيديد_بوستجريس_وتيلس_ينسور_فولدير_بيرميسيونس": "embedded_postgres.utils.ensure_folder_permissions",
    "يمبيديد_بوستجريس_وتيلس_ينسور_وسير_يكسيستس": "embedded_postgres.utils.ensure_user_exists",
}

EMBEDDED_POSTGRES_CONSTS = {
}

IMPORT_MODULES = ['embedded_postgres', 'embedded_postgres.postgres_server', 'embedded_postgres.utils']
IMPORT_CHECK = r"(?<![\w.])(?:embedded_postgres)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EMBEDDED_POSTGRES_HELP = [
    "# embedded_postgres - مكتبة embedded_postgres للغة APL",
]

_EMBEDDED_POSTGRES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _embedded_postgres_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EMBEDDED_POSTGRES_CONSTS:
        return EMBEDDED_POSTGRES_CONSTS[word]
    if word in EMBEDDED_POSTGRES_FUNCS:
        return EMBEDDED_POSTGRES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EMBEDDED_POSTGRES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EMBEDDED_POSTGRES_TOKEN.sub(_embedded_postgres_replace, text)
