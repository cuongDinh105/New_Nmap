from nmap_unleashed.cli import cli

print(f"type(cli): {type(cli)}")
print(f"cli.name: {cli.name}")
print(f"cli.commands.keys(): {list(cli.commands.keys())}")

for name in cli.commands:
    print(f"repr(cli.commands['{name}']): {repr(cli.commands[name])}")
    print(f"  callback: {cli.commands[name].callback}")
