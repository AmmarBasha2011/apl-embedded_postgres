Last updated: 2026-12-05

# مكتبة embedded_postgres للغة APL

مكتبة embedded_postgres للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `embedded_postgres`.

## التثبيت

```
عمار مكتبة تحميل embedded_postgres
```

أو من داخل مشروعك:

```apl
استورد embedded_postgres
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `embedded_postgres`، فلازم تكون متسطبة:

```
pip install embedded-postgres
```

## الكلمات اللي بتضيفها

**25 عنصراً عربياً** (الدوال: 25، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يمبيديد_بوستجريس_بوستجريس_سيرفير_بوستجريس_سيرفير` | `embedded_postgres.postgres_server.PostgresServer` | دالة |
| `يمبيديد_بوستجريس_بوستجريس_سيرفير_بوستجريس_سيرفير_بسقل` | `embedded_postgres.postgres_server.PostgresServer.psql` | دالة |
| `يمبيديد_بوستجريس_بوستجريس_سيرفير_بوستجريس_سيرفير_جلب_بوستماستير_معلومات` | `embedded_postgres.postgres_server.PostgresServer.get_postmaster_info` | دالة |
| `يمبيديد_بوستجريس_بوستجريس_سيرفير_بوستجريس_سيرفير_جلب_بيد` | `embedded_postgres.postgres_server.PostgresServer.get_pid` | دالة |
| `يمبيديد_بوستجريس_بوستجريس_سيرفير_بوستجريس_سيرفير_جلب_وري` | `embedded_postgres.postgres_server.PostgresServer.get_uri` | دالة |
| `يمبيديد_بوستجريس_بوستجريس_سيرفير_بوستجريس_سيرفير_كلينوب` | `embedded_postgres.postgres_server.PostgresServer.cleanup` | دالة |
| `يمبيديد_بوستجريس_بوستجريس_سيرفير_بوستجريس_سيرفير_ينسور_بجداتا_ينيتيد` | `embedded_postgres.postgres_server.PostgresServer.ensure_pgdata_inited` | دالة |
| `يمبيديد_بوستجريس_بوستجريس_سيرفير_بوستجريس_سيرفير_ينسور_بوستجريس_رونينج` | `embedded_postgres.postgres_server.PostgresServer.ensure_postgres_running` | دالة |
| `يمبيديد_بوستجريس_بوستجريس_سيرفير_جلب_سيرفير` | `embedded_postgres.postgres_server.get_server` | دالة |
| `يمبيديد_بوستجريس_وتيلس_بروسيس_هل_رونينج` | `embedded_postgres.utils.process_is_running` | دالة |
| `يمبيديد_بوستجريس_وتيلس_بوستماستير_معلومات` | `embedded_postgres.utils.PostmasterInfo` | دالة |
| `يمبيديد_بوستجريس_وتيلس_بوستماستير_معلومات_اقرأ_فروم_بجداتا` | `embedded_postgres.utils.PostmasterInfo.read_from_pgdata` | دالة |
| `يمبيديد_بوستجريس_وتيلس_بوستماستير_معلومات_جلب_وري` | `embedded_postgres.utils.PostmasterInfo.get_uri` | دالة |
| `يمبيديد_بوستجريس_وتيلس_بوستماستير_معلومات_هل_رونينج` | `embedded_postgres.utils.PostmasterInfo.is_running` | دالة |
| `يمبيديد_بوستجريس_وتيلس_جد_سويتابل_بورت` | `embedded_postgres.utils.find_suitable_port` | دالة |
| `يمبيديد_بوستجريس_وتيلس_جد_سويتابل_سوكيت_دير` | `embedded_postgres.utils.find_suitable_socket_dir` | دالة |
| `يمبيديد_بوستجريس_وتيلس_ديسك_قائمة` | `embedded_postgres.utils.DiskList` | دالة |
| `يمبيديد_بوستجريس_وتيلس_ديسك_قائمة_بوت` | `embedded_postgres.utils.DiskList.put` | دالة |
| `يمبيديد_بوستجريس_وتيلس_ديسك_قائمة_جلب` | `embedded_postgres.utils.DiskList.get` | دالة |
| `يمبيديد_بوستجريس_وتيلس_ديسك_قائمة_جلب_اند_أضف` | `embedded_postgres.utils.DiskList.get_and_add` | دالة |
| `يمبيديد_بوستجريس_وتيلس_ديسك_قائمة_جلب_اند_احذف` | `embedded_postgres.utils.DiskList.get_and_remove` | دالة |
| `يمبيديد_بوستجريس_وتيلس_سوكيت_اسم_طول_وك` | `embedded_postgres.utils.socket_name_length_ok` | دالة |
| `يمبيديد_بوستجريس_وتيلس_ينسور_بريفيكس_بيرميسيونس` | `embedded_postgres.utils.ensure_prefix_permissions` | دالة |
| `يمبيديد_بوستجريس_وتيلس_ينسور_فولدير_بيرميسيونس` | `embedded_postgres.utils.ensure_folder_permissions` | دالة |
| `يمبيديد_بوستجريس_وتيلس_ينسور_وسير_يكسيستس` | `embedded_postgres.utils.ensure_user_exists` | دالة |
