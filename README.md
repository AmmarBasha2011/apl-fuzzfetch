# مكتبة fuzzfetch للغة APL

مكتبة fuzzfetch للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fuzzfetch`.

## التثبيت

```
عمار مكتبة تحميل fuzzfetch
```

أو من داخل مشروعك:

```apl
استورد fuzzfetch
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fuzzfetch`، فلازم تكون متسطبة:

```
pip install fuzzfetch
```

## الكلمات اللي بتضيفها

**56 عنصراً عربياً** (الدوال: 45، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فوزفيتش_ارجس_فيتشير_ارجس` | `fuzzfetch.args.FetcherArgs` | دالة |
| `فوزفيتش_ارجس_فيتشير_ارجس_بارس_ارجس` | `fuzzfetch.args.FetcherArgs.parse_args` | دالة |
| `فوزفيتش_ارجس_فيتشير_ارجس_سانيتي_تشيك` | `fuzzfetch.args.FetcherArgs.sanity_check` | دالة |
| `فوزفيتش_دونلود_جلب_ورل` | `fuzzfetch.download.get_url` | دالة |
| `فوزفيتش_دونلود_دونلود_ورل` | `fuzzfetch.download.download_url` | دالة |
| `فوزفيتش_دونلود_ريسولف_ورل` | `fuzzfetch.download.resolve_url` | دالة |
| `فوزفيتش_دونلود_سي` | `fuzzfetch.download.si` | دالة |
| `فوزفيتش_دونلود_يك` | `fuzzfetch.download.iec` | دالة |
| `فوزفيتش_كور_فيتشير` | `fuzzfetch.core.Fetcher` | دالة |
| `فوزفيتش_كور_فيتشير_ارتيفاكت_ورل` | `fuzzfetch.core.Fetcher.artifact_url` | دالة |
| `فوزفيتش_كور_فيتشير_جلب_اوتو_اسم` | `fuzzfetch.core.Fetcher.get_auto_name` | دالة |
| `فوزفيتش_كور_فيتشير_دونلود_ابك` | `fuzzfetch.core.Fetcher.download_apk` | دالة |
| `فوزفيتش_كور_فيتشير_ريسولف_تارجيتس` | `fuzzfetch.core.Fetcher.resolve_targets` | دالة |
| `فوزفيتش_كور_فيتشير_ريسولف_يسر` | `fuzzfetch.core.Fetcher.resolve_esr` | دالة |
| `فوزفيتش_كور_فيتشير_فروم_ارجس` | `fuzzfetch.core.Fetcher.from_args` | دالة |
| `فوزفيتش_كور_فيتشير_مين` | `fuzzfetch.core.Fetcher.main` | دالة |
| `فوزفيتش_كور_فيتشير_يكستراكت_اضمم` | `fuzzfetch.core.Fetcher.extract_zip` | دالة |
| `فوزفيتش_كور_فيتشير_يكستراكت_بويلد` | `fuzzfetch.core.Fetcher.extract_build` | دالة |
| `فوزفيتش_كور_فيتشير_يكستراكت_تار` | `fuzzfetch.core.Fetcher.extract_tar` | دالة |
| `فوزفيتش_كور_فيتشير_يكستراكت_دمج` | `fuzzfetch.core.Fetcher.extract_dmg` | دالة |
| `فوزفيتش_مسار_رمتري` | `fuzzfetch.path.rmtree` | دالة |
| `فوزفيتش_مسار_سيملينك` | `fuzzfetch.path.symlink` | دالة |
| `فوزفيتش_مسار_ونيرور` | `fuzzfetch.path.onerror` | دالة |
| `فوزفيتش_مسار_يسلينك` | `fuzzfetch.path.islink` | دالة |
| `فوزفيتش_موديلس_بلاتفورم` | `fuzzfetch.models.Platform` | دالة |
| `فوزفيتش_موديلس_بلاتفورم_اوتو_اسم_بريفيكس` | `fuzzfetch.models.Platform.auto_name_prefix` | دالة |
| `فوزفيتش_موديلس_بلاتفورم_فروم_بلاتفورم_جويس` | `fuzzfetch.models.Platform.from_platform_guess` | دالة |
| `فوزفيتش_موديلس_بويلد_أعلام` | `fuzzfetch.models.BuildFlags` | دالة |
| `فوزفيتش_موديلس_بويلد_أعلام_بويلد_نص` | `fuzzfetch.models.BuildFlags.build_string` | دالة |
| `فوزفيتش_موديلس_بويلد_أعلام_حدّث_فروم_نص` | `fuzzfetch.models.BuildFlags.update_from_string` | دالة |
| `فوزفيتش_موديلس_بويلد_تاسك` | `fuzzfetch.models.BuildTask` | دالة |
| `فوزفيتش_موديلس_بويلد_تاسك_يتيرال` | `fuzzfetch.models.BuildTask.iterall` | دالة |
| `فوزفيتش_موديلس_بويلد_سيرتش_وردير` | `fuzzfetch.models.BuildSearchOrder` | دالة |
| `فوزفيتش_موديلس_ضرب` | `fuzzfetch.models.Product` | دالة |
| `فوزفيتش_موديلس_ضرب_بريفيكس_برانتش` | `fuzzfetch.models.Product.prefix_branch` | دالة |
| `فوزفيتش_موديلس_ضرب_بريفيكس_برانتش_شورت` | `fuzzfetch.models.Product.prefix_branch_short` | دالة |
| `فوزفيتش_موديلس_هج_ريفيسيون` | `fuzzfetch.models.HgRevision` | دالة |
| `فوزفيتش_وتيلس_هل_تاريخ` | `fuzzfetch.utils.is_date` | دالة |
| `فوزفيتش_وتيلس_هل_ريف` | `fuzzfetch.utils.is_rev` | دالة |
| `فوزفيتش_وتيلس_هل_ناميسباك` | `fuzzfetch.utils.is_namespace` | دالة |
| `فوزفيتش_وتيلس_يكستراكت_برانتش_فروم_نس` | `fuzzfetch.utils.extract_branch_from_ns` | دالة |
| `فوزفيتش_يرورس_فيتشير_استثناء` | `fuzzfetch.errors.FetcherException` | دالة |
| `فوزفيتش_يكستراكت_يكستراكت_اضمم` | `fuzzfetch.extract.extract_zip` | دالة |
| `فوزفيتش_يكستراكت_يكستراكت_تار` | `fuzzfetch.extract.extract_tar` | دالة |
| `فوزفيتش_يكستراكت_يكستراكت_دمج` | `fuzzfetch.extract.extract_dmg` | دالة |
| `فوزفيتش_كور_BUG_URL` | `fuzzfetch.core.BUG_URL` | ثابت |
| `فوزفيتش_كور_DEBUG` | `fuzzfetch.core.DEBUG` | ثابت |
| `فوزفيتش_كور_HAVE_سينتري` | `fuzzfetch.core.HAVE_SENTRY` | ثابت |
| `فوزفيتش_كور_INFO` | `fuzzfetch.core.INFO` | ثابت |
| `فوزفيتش_كور_TYPE_تشيكينج` | `fuzzfetch.core.TYPE_CHECKING` | ثابت |
| `فوزفيتش_كور_وارنينج` | `fuzzfetch.core.WARNING` | ثابت |
| `فوزفيتش_موديلس_TYPE_تشيكينج` | `fuzzfetch.models.TYPE_CHECKING` | ثابت |
| `فوزفيتش_موديلس_بويلد_تاسك_تاسكلوستير_API` | `fuzzfetch.models.BuildTask.TASKCLUSTER_API` | ثابت |
| `فوزفيتش_يكستراكت_PIPE` | `fuzzfetch.extract.PIPE` | ثابت |
| `فوزفيتش_يكستراكت_S_IREAD` | `fuzzfetch.extract.S_IREAD` | ثابت |
| `فوزفيتش_يكستراكت_XZ_PATH` | `fuzzfetch.extract.XZ_PATH` | ثابت |
