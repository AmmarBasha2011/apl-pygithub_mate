"""مولّد تلقائياً — مكتبة pygithub_mate لـ APL.

مكتبة pygithub_mate للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pygithub_mate، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYGITHUB_MATE_FUNCS = {
    "بيجيثوب_مات_أساس_أساس_جيت_هوب_ابي_رونير": "pygithub_mate.base.BaseGitHubApiRunner",
    "بيجيثوب_مات_أساس_أساس_جيت_هوب_ابي_رونير_غ": "pygithub_mate.base.BaseGitHubApiRunner.gh",
    "بيجيثوب_مات_أساس_أساس_لوجير": "pygithub_mate.base.BaseLogger",
    "بيجيثوب_مات_أساس_أساس_لوجير_برينتير": "pygithub_mate.base.BaseLogger.printer",
    "بيجيثوب_مات_أساس_أساس_لوجير_شورتين_شا": "pygithub_mate.base.BaseLogger.shorten_sha",
    "بيجيثوب_مات_أساس_أساس_لوجير_معلومات": "pygithub_mate.base.BaseLogger.info",
    "بيجيثوب_مات_أساس_تاج_اند_ريف": "pygithub_mate.base.TagAndRef",
    "بيجيثوب_مات_أساس_تاج_اند_ريف_يكسيستس": "pygithub_mate.base.TagAndRef.exists",
    "بيجيثوب_مات_أساس_ريليس_اند_تاج_اند_ريف": "pygithub_mate.base.ReleaseAndTagAndRef",
    "بيجيثوب_مات_أساس_ريليس_اند_تاج_اند_ريف_يكسيستس": "pygithub_mate.base.ReleaseAndTagAndRef.exists",
    "بيجيثوب_مات_ريبو_أساس_جيت_هوب_ريبو": "pygithub_mate.repo.BaseGitHubRepo",
    "بيجيثوب_مات_ريبو_أساس_جيت_هوب_ريبو_إنشاء_تاج_عند_كوميت": "pygithub_mate.repo.BaseGitHubRepo.create_tag_on_commit",
    "بيجيثوب_مات_ريبو_أساس_جيت_هوب_ريبو_إنشاء_تاج_عند_لاتيست_كوميت_عند_افتراضي_برانتش": "pygithub_mate.repo.BaseGitHubRepo.create_tag_on_latest_commit_on_default_branch",
    "بيجيثوب_مات_ريبو_أساس_جيت_هوب_ريبو_إنشاء_ريليس": "pygithub_mate.repo.BaseGitHubRepo.create_release",
    "بيجيثوب_مات_ريبو_أساس_جيت_هوب_ريبو_احذف_تاج": "pygithub_mate.repo.BaseGitHubRepo.delete_tag",
    "بيجيثوب_مات_ريبو_أساس_جيت_هوب_ريبو_احذف_ريليس": "pygithub_mate.repo.BaseGitHubRepo.delete_release",
    "بيجيثوب_مات_ريبو_أساس_جيت_هوب_ريبو_بوت_اسيتس_إلى_ريليس": "pygithub_mate.repo.BaseGitHubRepo.put_assets_to_release",
    "بيجيثوب_مات_ريبو_أساس_جيت_هوب_ريبو_بوت_تاج_عند_كوميت": "pygithub_mate.repo.BaseGitHubRepo.put_tag_on_commit",
    "بيجيثوب_مات_ريبو_أساس_جيت_هوب_ريبو_بوت_تاج_عند_لاتيست_كوميت_عند_افتراضي_برانتش": "pygithub_mate.repo.BaseGitHubRepo.put_tag_on_latest_commit_on_default_branch",
    "بيجيثوب_مات_ريبو_أساس_جيت_هوب_ريبو_بوت_تاج_عند_لاتيست_كوميت_عند_برانتش": "pygithub_mate.repo.BaseGitHubRepo.put_tag_on_latest_commit_on_branch",
    "بيجيثوب_مات_ريبو_أساس_جيت_هوب_ريبو_بوت_ريليس": "pygithub_mate.repo.BaseGitHubRepo.put_release",
    "بيجيثوب_مات_ريبو_أساس_جيت_هوب_ريبو_بوت_ريليس_عند_لاتيست_كوميت_عند_افتراضي_برانتش": "pygithub_mate.repo.BaseGitHubRepo.put_release_on_latest_commit_on_default_branch",
    "بيجيثوب_مات_ريبو_أساس_جيت_هوب_ريبو_بوت_ريليس_عند_لاتيست_كوميت_عند_برانتش": "pygithub_mate.repo.BaseGitHubRepo.put_release_on_latest_commit_on_branch",
    "بيجيثوب_مات_ريبو_أساس_جيت_هوب_ريبو_جلب_جيت_تاج_اند_ريف": "pygithub_mate.repo.BaseGitHubRepo.get_git_tag_and_ref",
    "بيجيثوب_مات_ريبو_أساس_جيت_هوب_ريبو_جلب_جيت_ريليس": "pygithub_mate.repo.BaseGitHubRepo.get_git_release",
    "بيجيثوب_مات_ريبو_أساس_جيت_هوب_ريبو_جلب_لاتيست_كوميت_شا_عند_افتراضي_برانتش": "pygithub_mate.repo.BaseGitHubRepo.get_latest_commit_sha_on_default_branch",
    "بيجيثوب_مات_ريبو_أساس_جيت_هوب_ريبو_جلب_لاتيست_كوميت_شا_عند_برانتش": "pygithub_mate.repo.BaseGitHubRepo.get_latest_commit_sha_on_branch",
    "بيجيثوب_مات_ريبو_أساس_جيت_هوب_ريبو_ريبو": "pygithub_mate.repo.BaseGitHubRepo.repo",
    "بيجيثوب_مات_ريبو_أساس_جيت_هوب_ريبو_ريبو_افتراضي_برانتش_اسم": "pygithub_mate.repo.BaseGitHubRepo.repo_default_branch_name",
    "بيجيثوب_مات_ريبو_أساس_جيت_هوب_ريبو_ريبو_فول_اسم": "pygithub_mate.repo.BaseGitHubRepo.repo_full_name",
    "بيجيثوب_مات_ريبو_أساس_جيت_هوب_ريبو_لاتيست_كوميت_شا_عند_افتراضي_برانتش": "pygithub_mate.repo.BaseGitHubRepo.latest_commit_sha_on_default_branch",
    "بيجيثوب_مات_ريبو_أساس_جيت_هوب_ريبو_هل_تاج_لاتيست_عند_افتراضي_برانتش": "pygithub_mate.repo.BaseGitHubRepo.is_tag_latest_on_default_branch",
    "بيجيثوب_مات_ريبو_هل_تاج_لاتيست_عند_افتراضي_برانتش_نتيجة": "pygithub_mate.repo.IsTagLatestOnDefaultBranchResult",
    "بيجيثوب_مات_فيندور_بيتيست_كوف_هيلبير_تيمب_كود": "pygithub_mate.vendor.pytest_cov_helper.temp_cwd",
    "بيجيثوب_مات_فيندور_بيتيست_كوف_هيلبير_شغّل_كوف_تيست": "pygithub_mate.vendor.pytest_cov_helper.run_cov_test",
    "بيجيثوب_مات_فيندور_بيتيست_كوف_هيلبير_شغّل_ونيت_تيست": "pygithub_mate.vendor.pytest_cov_helper.run_unit_test",
    "بيجيثوب_مات_فيندور_هاشيس_هاش_الجو_ينوم": "pygithub_mate.vendor.hashes.HashAlgoEnum",
    "بيجيثوب_مات_فيندور_هاشيس_هاشيس": "pygithub_mate.vendor.hashes.Hashes",
    "بيجيثوب_مات_فيندور_هاشيس_هاشيس_من_باثس": "pygithub_mate.vendor.hashes.Hashes.of_paths",
    "بيجيثوب_مات_فيندور_هاشيس_هاشيس_من_بايتات": "pygithub_mate.vendor.hashes.Hashes.of_bytes",
    "بيجيثوب_مات_فيندور_هاشيس_هاشيس_من_فولدير": "pygithub_mate.vendor.hashes.Hashes.of_folder",
    "بيجيثوب_مات_فيندور_هاشيس_هاشيس_من_ملف": "pygithub_mate.vendor.hashes.Hashes.of_file",
    "بيجيثوب_مات_فيندور_هاشيس_هاشيس_من_ملف_وبجيكت": "pygithub_mate.vendor.hashes.Hashes.of_file_object",
    "بيجيثوب_مات_فيندور_هاشيس_هاشيس_من_نص": "pygithub_mate.vendor.hashes.Hashes.of_str",
    "بيجيثوب_مات_فيندور_هاشيس_هاشيس_من_نص_ور_بايتات": "pygithub_mate.vendor.hashes.Hashes.of_str_or_bytes",
    "بيجيثوب_مات_فيندور_هاشيس_هاشيس_وس_بيتيسديجيست": "pygithub_mate.vendor.hashes.Hashes.use_bytesdigest",
    "بيجيثوب_مات_فيندور_هاشيس_هاشيس_وس_شا_1": "pygithub_mate.vendor.hashes.Hashes.use_sha1",
    "بيجيثوب_مات_فيندور_هاشيس_هاشيس_وس_شا_224": "pygithub_mate.vendor.hashes.Hashes.use_sha224",
    "بيجيثوب_مات_فيندور_هاشيس_هاشيس_وس_شا_256": "pygithub_mate.vendor.hashes.Hashes.use_sha256",
    "بيجيثوب_مات_فيندور_هاشيس_هاشيس_وس_شا_384": "pygithub_mate.vendor.hashes.Hashes.use_sha384",
    "بيجيثوب_مات_فيندور_هاشيس_هاشيس_وس_شا_512": "pygithub_mate.vendor.hashes.Hashes.use_sha512",
    "بيجيثوب_مات_فيندور_هاشيس_هاشيس_وس_مد_5": "pygithub_mate.vendor.hashes.Hashes.use_md5",
    "بيجيثوب_مات_فيندور_هاشيس_هاشيس_وس_هيكسديجيست": "pygithub_mate.vendor.hashes.Hashes.use_hexdigesst",
    "بيجيثوب_مات_وتيلس_كالكولات_شا_256": "pygithub_mate.utils.calculate_sha256",
    "بيجيثوب_مات_يموجي_يموجي": "pygithub_mate.emoji.Emoji",
}

PYGITHUB_MATE_CONSTS = {
    "بيجيثوب_مات_باثس_باكاج_NAME": "pygithub_mate.paths.PACKAGE_NAME",
    "بيجيثوب_مات_يموجي_يموجي_GET": "pygithub_mate.emoji.Emoji.GET",
    "بيجيثوب_مات_يموجي_يموجي_إنشاء": "pygithub_mate.emoji.Emoji.CREATE",
    "بيجيثوب_مات_يموجي_يموجي_احذف": "pygithub_mate.emoji.Emoji.DELETE",
    "بيجيثوب_مات_يموجي_يموجي_حدّث": "pygithub_mate.emoji.Emoji.UPDATE",
}

IMPORT_MODULES = ['pygithub_mate', 'pygithub_mate.base', 'pygithub_mate.emoji', 'pygithub_mate.paths', 'pygithub_mate.repo', 'pygithub_mate.utils', 'pygithub_mate.vendor.hashes', 'pygithub_mate.vendor.pytest_cov_helper']
IMPORT_CHECK = r"(?<![\w.])(?:pygithub_mate)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYGITHUB_MATE_HELP = [
    "# pygithub_mate - مكتبة pygithub_mate للغة APL",
]

_PYGITHUB_MATE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pygithub_mate_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYGITHUB_MATE_CONSTS:
        return PYGITHUB_MATE_CONSTS[word]
    if word in PYGITHUB_MATE_FUNCS:
        return PYGITHUB_MATE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYGITHUB_MATE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYGITHUB_MATE_TOKEN.sub(_pygithub_mate_replace, text)
