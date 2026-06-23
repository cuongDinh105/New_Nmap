from pathlib import Path
from jinja2 import Environment, FileSystemLoader
from lxml import etree
from nmap_unleashed.core.merger_models import MergedScan

class ReportGenerator:
    def __init__(self, template_dir: Path = Path("src/nmap_unleashed/templates")):
        self.env = Environment(loader=FileSystemLoader(str(template_dir)), autoescape=True)

    def generate_html(self, merged_scan: MergedScan, output_path: Path) -> None:
        template = self.env.get_template("report.html")
        html_content = template.render(scan=merged_scan)
        with open(output_path, "w") as f:
            f.write(html_content)

    def generate_xml(self, merged_scan: MergedScan, output_path: Path) -> None:
        root = etree.Element("nmaprun")
        for ip, host in merged_scan.hosts.items():
            host_elem = etree.SubElement(root, "host")
            etree.SubElement(host_elem, "address", addr=ip, addrtype="ipv4")
            
            ports_elem = etree.SubElement(host_elem, "ports")
            for port_key, port_info in host.ports.items():
                proto, portid = port_key.split("/")
                port_elem = etree.SubElement(ports_elem, "port", portid=portid, protocol=proto)
                etree.SubElement(port_elem, "state", state=port_info["state"])
                etree.SubElement(port_elem, "service", name=port_info["service"])
        
        tree = etree.ElementTree(root)
        tree.write(str(output_path), encoding="UTF-8", xml_declaration=True, pretty_print=True)
