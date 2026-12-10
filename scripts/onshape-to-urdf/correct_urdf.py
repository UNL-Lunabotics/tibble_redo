# -----------------------------------------------------------------------------
# FILE:         correct_urdf.py
# AUTHOR:       Aiden Kimmerling <apkimmerling@gmail.com>
# CREATED:      10-01-2026
# LAST EDITED:  12-10-2026
# DESCRIPTION:  This script modifies a URDF that comes from onshape-to-robot. It
#               removes the `base_link`, removes the robot `name` and corrects the
#               package name. It can be used standalone, or with the accompanying 
#               `run.py` script. It will modify the URDF from `start_path` and save 
#               it as a new file at the `end_path` location.
# USAGE:        python3 scripts/onshape-to-urdf/correct_urdf.py "/path/to/onshape/urdf" "/path/to/new/urdf"
# DEPENDS:      python3
# LICENSE:      Apache 2.0
# -----------------------------------------------------------------------------

import sys
import re
from pathlib import Path

src, dst = map(Path, sys.argv[1:3])
contents = src.read_text(encoding="utf-8")

# Remove robot name
contents = re.sub(r'<robot name=".*?">', '<robot>', contents)

# Remove base_link
contents = re.sub(
    r'\s*<!--\s*(?:Link\s+)?base_link\s*-->\s*<link name="base_link">.*?</link>',
    '',
    contents,
    flags=re.DOTALL
)

# Correct mesh package
contents = contents.replace("package://assets", "package://description/urdf/meshes")

dst.write_text(contents, encoding="utf-8")
