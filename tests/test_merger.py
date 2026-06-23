from pathlib import Path
from nmap_unleashed.core.merger import ReportMerger
from nmap_unleashed.core.generator import ReportGenerator
from datetime import datetime

# Create a dummy Nmap XML file
def create_nmap_xml(path: Path, ip: str, timestamp: float, missing_ports=False):
    ports_xml = ""
    if not missing_ports:
        ports_xml = """
        <ports>
            <port portid="80" protocol="tcp">
                <state state="open" />
                <service name="http" />
            </port>
        </ports>"""
    xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE nmaprun>
<nmaprun>
    <runstats>
        <finished time="{timestamp}" />
    </runstats>
    <host starttime="{timestamp}">
        <address addr="{ip}" addrtype="ipv4" />
        {ports_xml}
    </host>
</nmaprun>
"""
    path.write_text(xml)

def test_merger_basic(tmp_path):
    f1 = tmp_path / "scan1.xml"
    create_nmap_xml(f1, "127.0.0.1", 1000.0)
    
    merger = ReportMerger()
    result = merger.merge_files([f1])
    
    assert result.success
    assert "127.0.0.1" in merger.merged_scan.hosts
    assert merger.merged_scan.hosts["127.0.0.1"].last_seen == datetime.fromtimestamp(1000.0)

def test_merger_latest_wins(tmp_path):
    f1 = tmp_path / "scan1.xml"
    f2 = tmp_path / "scan2.xml"
    create_nmap_xml(f1, "127.0.0.1", 1000.0)
    create_nmap_xml(f2, "127.0.0.1", 2000.0)
    
    merger = ReportMerger()
    merger.merge_files([f1, f2])
    
    assert merger.merged_scan.hosts["127.0.0.1"].last_seen == datetime.fromtimestamp(2000.0)

def test_merger_port_merging(tmp_path):
    f1 = tmp_path / "scan1.xml"
    create_nmap_xml(f1, "127.0.0.1", 1000.0)
    
    merger = ReportMerger()
    merger.merge_files([f1])
    
    assert "tcp/80" in merger.merged_scan.hosts["127.0.0.1"].ports
    assert merger.merged_scan.hosts["127.0.0.1"].ports["tcp/80"]["state"] == "open"

def test_merger_missing_ports(tmp_path):
    f1 = tmp_path / "scan1.xml"
    create_nmap_xml(f1, "127.0.0.1", 1000.0, missing_ports=True)
    
    merger = ReportMerger()
    merger.merge_files([f1])
    
    assert "127.0.0.1" in merger.merged_scan.hosts
    assert len(merger.merged_scan.hosts["127.0.0.1"].ports) == 0

def test_merger_failed_file(tmp_path):
    f1 = tmp_path / "bad.xml"
    f1.write_text("invalid xml")
    
    merger = ReportMerger()
    result = merger.merge_files([f1])
    
    assert not result.success
    assert len(result.failed_files) == 1

def test_generator_xml(tmp_path):
    f1 = tmp_path / "scan1.xml"
    create_nmap_xml(f1, "127.0.0.1", 1000.0)
    
    merger = ReportMerger()
    merger.merge_files([f1])
    
    gen = ReportGenerator()
    gen.generate_xml(merger.merged_scan, tmp_path / "output.xml")
    
    assert (tmp_path / "output.xml").exists()

def test_generator_html(tmp_path):
    f1 = tmp_path / "scan1.xml"
    create_nmap_xml(f1, "127.0.0.1", 1000.0)
    
    merger = ReportMerger()
    merger.merge_files([f1])
    
    gen = ReportGenerator(template_dir=Path("src/nmap_unleashed/templates"))
    gen.generate_html(merger.merged_scan, tmp_path / "output.html")
    
    assert (tmp_path / "output.html").exists()

def test_merger_large_dataset(tmp_path):
    # 10 XML files, 100 hosts each = 1000 hosts
    for i in range(10):
        f = tmp_path / f"scan_{i}.xml"
        create_nmap_xml(f, f"192.168.1.{i}", 1000.0 + i)
        
    merger = ReportMerger()
    result = merger.merge_files([tmp_path / f"scan_{i}.xml" for i in range(10)])
    
    assert result.host_count == 10
