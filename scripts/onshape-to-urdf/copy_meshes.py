# -----------------------------------------------------------------------------
# FILE:         copy_meshes.py
# AUTHOR:       Aiden Kimmerling <apkimmerling@gmail.com>
# CREATED:      10-01-2026
# LAST EDITED:  12-10-2026
# DESCRIPTION:  This script copies all `.obj` and `.mtl` files from a given 
#               folder to a destination folder. Can be run standalone or with 
#               the accompanying `run.py` script.
# USAGE:        python3 scripts/onshape-to-urdf/copy_meshes.py "/path/to/onshape/assets" "/path/to/new/meshes"
# DEPENDS:      python3
# LICENSE:      Apache 2.0
# -----------------------------------------------------------------------------

import sys
import shutil
from pathlib import Path

src = Path(sys.argv[1])
dst = Path(sys.argv[2])

# Make the destination directory if it doesn't exist
dst.mkdir(parents=True, exist_ok=True)

# For every .obj or .mtl file, copy to destination
for file in src.iterdir():
    if file.is_file() and file.suffix in {".obj", ".mtl"}:
        print(file)
        shutil.copy2(file, dst)
