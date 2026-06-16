import os          # F401: imported but never used
import sys         # F401: imported but never used
import json        # F811: redefined below
import json        # F811: redefined while unused

def parse_config(path):
    unused_var = "never used"   # F841: local variable assigned but never used
    with open(path) as f:
        return json.load(f)
