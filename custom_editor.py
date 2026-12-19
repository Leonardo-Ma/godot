# Editor build
# Usage: scons profile=custom_editor.py
platform = "linuxbsd"
target = "editor"

precision = "double"
dev_build = "no"
debug_symbols = "no"
lto = "none"

# Screen reader driver needs separate SDK download, otherwise build warns and disables it
accesskit = "no"
