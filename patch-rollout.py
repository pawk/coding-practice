# Patch Rollout
# A data center is a grid of server slots, given as a list of strings:

# 'P': a server that's already patched
# 'U': an unpatched server
# '.': an empty slot
# Every minute, each patched server passes the patch to its unpatched neighbours up, down, left and right, not diagonally. The patch can't cross an empty slot.

# Write rollout_time(grid: list[str]) -> int to return the number of minutes until every server is patched, or -1 if some server can never be reached.

