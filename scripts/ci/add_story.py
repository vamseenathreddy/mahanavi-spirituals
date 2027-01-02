"""Put one video that is already posted on the Page's and Instagram's Stories (owner, 2 Jan 2027). Prints results only.

    python3 scripts/ci/add_story.py meta.mp4
"""
import os
import sys
from pathlib import Path

from channels.engine import meta

where = meta.targets(os.environ[meta.TOKEN_ENV].strip())
done = [meta.add_story(name, Path(sys.argv[1]), where[key], where["token"], ai=True)
        for name, key in (("facebook", "page"), ("instagram", "instagram"))]
sys.exit(0 if all(done) else 1)
