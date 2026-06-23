from nmap_unleashed.cli import cli
for name, command in cli.commands.items():
    print(f"\nCommand: {name}")
    for p in command.params:
        print(f"Param: {p.name}, Type: {type(p).__name__}, Nargs: {p.nargs}")
