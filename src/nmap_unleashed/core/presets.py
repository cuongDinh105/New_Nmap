from nmap_unleashed.core.preset_models import Preset, PresetSource

BUILTIN_PRESETS = [
    Preset(name="fast", arguments=["-F", "-sV"], source=PresetSource.BUILTIN),
    Preset(name="intense", arguments=["-p-", "-A"], source=PresetSource.BUILTIN),
    Preset(name="stealth", arguments=["-sS", "-T2"], source=PresetSource.BUILTIN),
    Preset(name="service", arguments=["-sV"], source=PresetSource.BUILTIN),
    Preset(
        name="web",
        arguments=["-sV", "-sC", "--script=http-title"],
        source=PresetSource.BUILTIN,
    ),
    Preset(name="safe", arguments=["-sS", "-sV", "-T2"], source=PresetSource.BUILTIN),
]
