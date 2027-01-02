"""Set our own thumbnail on a Facebook reel that is already up (owner asked, 2 Jan 2027). Prints results only.

    python3 scripts/ci/set_meta_cover.py VIDEO_ID thumb.jpg
"""
import os
import sys
from pathlib import Path

from channels.engine import meta

where = meta.targets(os.environ[meta.TOKEN_ENV].strip())
done = []
meta.facebook_cover(sys.argv[1], Path(sys.argv[2]), where["token"], say=lambda line: (print(line), done.append(line)))
sys.exit(0 if "facebook: cover set" in done else 1)
