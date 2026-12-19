# Double check these upon release
# Usage: scons profile=custom_release_linux.py
platform = "linuxbsd"
target = "template_release"
precision = "double"
production = "yes"
lto = "full"
debug_symbols = "no"

module_mono_enabled = "no"
module_openxr_enabled = "no"
module_mobile_vr_enabled = "no"
module_webxr_enabled = "no"
module_webrtc_enabled = "no"
module_camera_enabled = "no"
module_csg_enabled = "no"
module_gridmap_enabled = "no"