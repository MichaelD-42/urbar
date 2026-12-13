# Sourced by both hooks in hooks.json, with brain.py's arguments: runs brain.py with the first Python 3.12 or later.
for py in python3 python py; do
	"$py" -c 'import sys; sys.exit(sys.version_info < (3, 12))' >/dev/null 2>&1 &&
		exec "$py" "${CLAUDE_PLUGIN_ROOT}/skills/brain/scripts/brain.py" "$@"
done
echo 'urbar: the hook needs Python 3.12 or later on PATH as python3, python or py' >&2
