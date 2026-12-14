from pathlib import Path

import fastf1


CACHE_DIR = Path(__file__).parent / ".fastf1_cache"
CACHE_DIR.mkdir(exist_ok=True)
fastf1.Cache.configure(cache_dir=str(CACHE_DIR))
