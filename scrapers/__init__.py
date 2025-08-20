import pkgutil
import importlib

# Collect all scrapers that define get_latest_news()
scrapers = []
for _, module_name, _ in pkgutil.iter_modules(__path__):
    module = importlib.import_module(f"{__name__}.{module_name}")
    if hasattr(module, "get_latest_news"):
        scrapers.append((module_name, module.get_latest_news))
