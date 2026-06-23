from datetime import datetime
from pathlib import Path
from typing import List, Any
from lxml import etree
from nmap_unleashed.core.merger_models import MergedHost, MergedScan, MergeResult, MergeStatistics

class ReportMerger:
    def __init__(self) -> None:
        self.merged_scan = MergedScan()
        self.statistics = MergeStatistics()

    def merge_files(self, files: List[Path]) -> MergeResult:
        """Merges multiple Nmap XML reports."""
        self.statistics.total_files = len(files)
        
        failed_files = []
        for file in files:
            try:
                self._merge_file(file)
            except Exception:
                self.statistics.errors += 1
                failed_files.append(str(file))
                continue
        
        return MergeResult(
            success=self.statistics.errors == 0,
            processed_files=[str(f) for f in files],
            failed_files=failed_files,
            host_count=len(self.merged_scan.hosts)
        )

    def _merge_file(self, file: Path) -> None:
        """Merges a single Nmap XML report."""
        tree = etree.parse(str(file))
        root = tree.getroot()
        
        for host in root.findall("host"):
            address_elem = host.find("address")
            if address_elem is None:
                continue
            ip = address_elem.get("addr")
            if ip is None:
                continue
            
            if ip not in self.merged_scan.hosts:
                self.merged_scan.hosts[ip] = MergedHost(ip=ip)
                self.statistics.total_hosts += 1
            else:
                self.statistics.duplicate_hosts += 1
            
            merged_host = self.merged_scan.hosts[ip]
            
            # Merge host info
            starttime = host.get("starttime")
            if starttime:
                scan_time = datetime.fromtimestamp(float(starttime))
                if scan_time >= merged_host.last_seen:
                    merged_host.last_seen = scan_time
                    self._merge_ports(host, merged_host)
                
                # Clear element to free memory
                host.clear()
                parent = host.getparent()
                if parent is not None:
                    while host.getprevious() is not None:
                        del parent[0]

    def _merge_ports(self, host_element: Any, merged_host: MergedHost) -> None:
        ports = host_element.find("ports")
        if ports is None:
            return
        
        for port in ports.findall("port"):
            portid = port.get("portid")
            protocol = port.get("protocol")
            if portid is None or protocol is None:
                continue
            key = f"{protocol}/{portid}"
            
            # Simple merge: just store the port element as is for now
            # In a real scenario, you'd merge services, scripts, etc.
            if key not in merged_host.ports:
                merged_host.ports[key] = {}
            merged_host.ports[key]["protocol"] = protocol
            merged_host.ports[key]["portid"] = portid
            merged_host.ports[key]["state"] = port.find("state").get("state")
            
            service = port.find("service")
            if service is not None:
                merged_host.ports[key]["service"] = service.get("name")
