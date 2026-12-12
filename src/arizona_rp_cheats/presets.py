"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'Job Menu': 'Preset Job Menu on the Arizona RP page. Mark 38pk.',
    'Family Checklist': 'Family Checklist for Arizona RP. Mark aewc.',
    'House Notes twu': 'House Notes twu for Arizona RP.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# 97nq-ac7d
