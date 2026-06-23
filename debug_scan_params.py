from nmap_unleashed.cli import scan
for param in scan.params:
    print(f"Param: {param.name}, Type: {type(param)}, Required: {param.required}, Nargs: {param.nargs}")
