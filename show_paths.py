import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from django.urls import get_resolver


def show(patterns, prefix=""):
    for p in patterns:
        if hasattr(p, "url_patterns"):  # an include(), so go one level deeper
            show(p.url_patterns, prefix + str(p.pattern))
        else:
            print(f"/{prefix}{p.pattern}  ->  name='{p.name}'")


for entry in get_resolver().url_patterns:
    if str(entry.pattern).startswith("admin/"):
        continue  # skip the many built-in admin URLs
    if hasattr(entry, "url_patterns"):
        show(entry.url_patterns, str(entry.pattern))
    else:
        print(f"/{entry.pattern}  ->  name='{entry.name}'")