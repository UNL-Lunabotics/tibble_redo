# -----------------------------------------------------------------------------
# FILE:         run.py
# AUTHOR:       Aiden Kimmerling <apkimmerling@gmail.com>
# CREATED:      10-01-2026
# LAST EDITED:  12-10-2026
# DESCRIPTION:  This script sets up and runs both `correct_urdf.py` and 
#               `copy_meshes.py`. It has an optional argument for a urdf
#               name. It then runs `copy_meshes.py`, which is responsible
#               for, copying the OBJ and MTL files into the meshes folder.
#               Then, this script runs `correct_urdf.py`, which corrects
#               parts of the URDF, such as correcting the mesh package.
# USAGE:        python3 scripts/onshape-to-urdf/run.py "optional_urdf_name"
# DEPENDS:      python3
# LICENSE:      Apache 2.0
# -----------------------------------------------------------------------------

import sys
import subprocess
from pathlib import Path

script = Path("scripts/onshape-to-urdf")
export = script / "urdf_export_contents"
end = Path("ros2/description/urdf")

urdf_name = f"{sys.argv[1] if len(sys.argv) > 1 else 'test'}_core.xacro"

print("Copying OBJ and MTL files to meshes folder")
subprocess.run([sys.executable, script / "copy_meshes.py",
                export / "assets", end / "meshes"], check=True)

print("\nCorrecting the URDF")
subprocess.run([sys.executable, script / "correct_urdf.py",
                export / "robot.urdf", end / urdf_name], check=True)

print(f"\nDone!\nMeshes: {end}/meshes\nURDF: {end / urdf_name}")
