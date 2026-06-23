import shutil
import uuid
import click
from datetime import datetime
from pathlib import Path
from typing import List, Tuple, Any, Dict

from nmap_unleashed.config import DEFAULT_CONFIG
from nmap_unleashed.core.preset_manager import PresetManager
from nmap_unleashed.core.scanner import Scanner
from nmap_unleashed.core.merger import ReportMerger
from nmap_unleashed.core.generator import ReportGenerator
from nmap_unleashed.target import TargetLoader
from nmap_unleashed.doctor import run_doctor
from nmap_unleashed.logging_system.manager import get_logging_manager
from nmap_unleashed.anonymizer.tor_manager import TorManager
from nmap_unleashed.anonymizer.validators import validate_target, validate_safe_mode
from nmap_unleashed.logging_system.models import EventType, LogEntry

_monitor: Any = None

def check_nmap() -> bool:
    return shutil.which("nmap") is not None

def stop_all() -> None:
    global _monitor
    get_logging_manager().stop()
    if _monitor:
        _monitor.stop()
        _monitor = None

@click.command(name="nu")
@click.argument("targets", nargs=-1)
@click.option("--threads", default=DEFAULT_CONFIG.threads, type=int, help="Number of concurrent scan threads.")
@click.option("--kill-threshold", default=DEFAULT_CONFIG.kill_threshold, type=int, help="Timeout in minutes to kill a scan.")
@click.option("--net-warning", default=DEFAULT_CONFIG.net_warning, type=int, help="Network traffic warning threshold in KB/s.")
@click.option("--tor", is_flag=True, help="Enable Tor anonymization.")
@click.option("--preset", help="Use a predefined scan preset.")
@click.option("--dashboard", is_flag=True, help="Show interactive dashboard.")
@click.option("--wizard", is_flag=True, help="Start interactive scan wizard.")
@click.option("--doctor", is_flag=True, help="Run diagnostics.")
@click.option("--merge", multiple=True, type=click.Path(exists=True), help="Merge XML reports.")
@click.option("--merge-output", type=click.Path(), help="Output name for merged report.")
@click.option("--preset-list", is_flag=True, help="List presets.")
@click.option("--preset-create", nargs=2, help="Create preset (name args).")
@click.option("--preset-delete", help="Delete preset.")
@click.pass_context
def nu(
    ctx: click.Context,
    targets: Tuple[str, ...],
    threads: int,
    kill_threshold: int,
    net_warning: int,
    tor: bool,
    preset: str | None,
    dashboard: bool,
    wizard: bool,
    doctor: bool,
    merge: Tuple[str, ...],
    merge_output: str | None,
    preset_list: bool,
    preset_create: Tuple[str, str] | None,
    preset_delete: str | None,
) -> None:
    """Nmap Unleashed - Multi-process Nmap wrapper."""
    get_logging_manager().start()
    ctx.call_on_close(stop_all)
    
    # Utility commands
    if doctor:
        run_doctor()
        return

    if preset_list:
        manager = PresetManager()
        for p in manager.list_presets():
            click.echo(f"{p.name}: {' '.join(p.arguments)} ({p.source.value})")
        return

    if preset_create:
        manager = PresetManager()
        manager.create_preset(preset_create[0], preset_create[1].split())
        click.echo(f"Preset '{preset_create[0]}' created.")
        return

    if preset_delete:
        manager = PresetManager()
        manager.delete_preset(preset_delete)
        click.echo(f"Preset '{preset_delete}' deleted.")
        return

    if merge:
        if not merge_output:
            click.echo("Error: --merge-output required.")
            ctx.exit(1)
        merger = ReportMerger()
        result = merger.merge_files([Path(f) for f in merge])
        if result.success:
            generator = ReportGenerator()
            generator.generate_html(merger.merged_scan, Path(merge_output).with_suffix(".html"))
            generator.generate_xml(merger.merged_scan, Path(merge_output).with_suffix(".xml"))
            click.echo(f"Report merged into {merge_output}.xml and {merge_output}.html")
        else:
            click.echo("Failed to merge.")
        return

    # Scan/Dashboard handling
    if dashboard and not targets and not wizard:
        from nmap_unleashed.ui.dashboard import DashboardApp
        app = DashboardApp(None)
        app.run()
        return

    # Wizard
    if wizard:
        from nmap_unleashed.wizard import run_wizard
        wizard_config = run_wizard()
        targets = tuple(wizard_config["targets"])
        threads = wizard_config["threads"]
        preset = wizard_config["preset"]
        tor = wizard_config["tor"]

    if not targets:
        click.echo(ctx.get_help())
        return

    if not check_nmap() and not (ctx.obj and ctx.obj.get("TESTING", False)):
        click.echo("Error: Nmap not found.")
        ctx.exit(1)

    # Preset logic
    preset_args: List[str] = []
    if preset:
        preset_manager = PresetManager()
        p = preset_manager.get_preset(preset)
        if p:
            preset_args = p.arguments
        else:
            click.echo(f"Error: Preset '{preset}' not found.")
            ctx.exit(2)

    loader = TargetLoader()
    potential_targets: List[str] = []
    nmap_args = preset_args
    
    for arg in targets:
        if arg.startswith("-"):
            nmap_args.append(arg)
        elif loader.is_any_target(arg):
            potential_targets.append(arg)
        else:
            if loader.is_any_target(arg):
                potential_targets.append(arg)
            else:
                nmap_args.append(arg)

    # Tor logic
    if tor:
        if not validate_safe_mode(nmap_args):
            click.echo("Error: Flags -A, -O, -sU are blocked when --tor is enabled.")
            ctx.exit(1)
        try:
            tor_manager = TorManager()
            tor_manager.verify_exit_node()
            nmap_args = ["proxychains"] + nmap_args
        except Exception as e:
            click.echo(f"Tor anonymization failed: {e}")
            ctx.exit(1)

    expanded_targets = loader.expand_targets(potential_targets)
    if not expanded_targets:
        click.echo("Error: No valid targets.")
        ctx.exit(1)

    scanner = Scanner(threads=threads, log_queue=get_logging_manager().queue)
    for target in expanded_targets:
        scanner.enqueue(target, nmap_args)

    if dashboard:
        from nmap_unleashed.ui.dashboard import DashboardApp
        app = DashboardApp(scanner)
        app.run()
    else:
        try:
            scanner.start()
        except KeyboardInterrupt:
            scanner.stop()

def main() -> None:
    nu(obj={})
