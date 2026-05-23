#!/usr/bin/env python3
"""
Subdomain Finder - A powerful tool to discover subdomains of a target domain
"""

import argparse
import sys
import requests
import socket
import threading
from queue import Queue
from urllib.parse import urljoin
from collections import defaultdict
import json
from datetime import datetime

# Color codes for terminal output
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

class SubdomainFinder:
    def __init__(self, domain, wordlist=None, threads=50, timeout=5, verbose=False):
        self.domain = domain
        self.threads = threads
        self.timeout = timeout
        self.verbose = verbose
        self.found_subdomains = []
        self.queue = Queue()
        self.lock = threading.Lock()
        
        # Load wordlist
        if wordlist:
            with open(wordlist, 'r') as f:
                self.wordlist = [word.strip() for word in f.readlines()]
        else:
            # Default common subdomains
            self.wordlist = [
                'www', 'mail', 'ftp', 'localhost', 'webmail', 'smtp', 'pop', 'ns1',
                'ns2', 'cpanel', 'whm', 'autodiscover', 'autoconfig', 'admin', 'api',
                'app', 'blog', 'cdn', 'dev', 'staging', 'test', 'beta', 'demo',
                'images', 'static', 'download', 'uploads', 'files', 'docs', 'help',
                'shop', 'store', 'support', 'contact', 'mail2', 'secure', 'vpn',
                'dns', 'cache', 'proxy', 'search', 'video', 'media', 'stream',
                'git', 'jenkins', 'monitoring', 'status', 'dashboard', 'analytics',
                'auth', 'login', 'signin', 'register', 'account', 'profile'
            ]
    
    def check_subdomain(self, subdomain):
        """Check if a subdomain exists"""
        full_domain = f"{subdomain}.{self.domain}"
        
        try:
            # Try DNS resolution
            ip = socket.gethostbyname(full_domain)
            
            with self.lock:
                self.found_subdomains.append({
                    'subdomain': full_domain,
                    'ip': ip,
                    'timestamp': datetime.now().isoformat()
                })
                print(f"{Colors.OKGREEN}[+] Found: {full_domain} -> {ip}{Colors.ENDC}")
            
            if self.verbose:
                try:
                    # Try HTTP request
                    response = requests.get(f"http://{full_domain}", timeout=self.timeout)
                    print(f"    Status: {response.status_code}")
                except:
                    pass
            
            return True
        
        except socket.gaierror:
            if self.verbose:
                print(f"{Colors.FAIL}[-] {full_domain} not found{Colors.ENDC}")
            return False
        except Exception as e:
            if self.verbose:
                print(f"{Colors.WARNING}[!] Error checking {full_domain}: {str(e)}{Colors.ENDC}")
            return False
    
    def worker(self):
        """Worker thread function"""
        while True:
            subdomain = self.queue.get()
            if subdomain is None:
                break
            self.check_subdomain(subdomain)
            self.queue.task_done()
    
    def scan(self):
        """Start the subdomain scanning"""
        print(f"\n{Colors.HEADER}{Colors.BOLD}Subdomain Finder{Colors.ENDC}")
        print(f"{Colors.OKCYAN}Target: {self.domain}{Colors.ENDC}")
        print(f"{Colors.OKCYAN}Wordlist entries: {len(self.wordlist)}{Colors.ENDC}")
        print(f"{Colors.OKCYAN}Threads: {self.threads}{Colors.ENDC}")
        print(f"{Colors.BOLD}{'='*50}{Colors.ENDC}\n")
        
        # Fill queue with subdomains
        for subdomain in self.wordlist:
            self.queue.put(subdomain)
        
        # Start worker threads
        threads = []
        for _ in range(self.threads):
            t = threading.Thread(target=self.worker)
            t.start()
            threads.append(t)
        
        # Wait for queue to be processed
        self.queue.join()
        
        # Stop workers
        for _ in range(self.threads):
            self.queue.put(None)
        
        for t in threads:
            t.join()
        
        return self.found_subdomains
    
    def save_results(self, output_file):
        """Save results to file"""
        with open(output_file, 'w') as f:
            json.dump(self.found_subdomains, f, indent=2)
        print(f"{Colors.OKGREEN}[+] Results saved to {output_file}{Colors.ENDC}")
    
    def display_results(self):
        """Display the results"""
        print(f"\n{Colors.BOLD}{'='*50}{Colors.ENDC}")
        print(f"{Colors.BOLD}Results: {len(self.found_subdomains)} subdomains found{Colors.ENDC}")
        print(f"{Colors.BOLD}{'='*50}{Colors.ENDC}\n")
        
        if self.found_subdomains:
            print(f"{Colors.OKBLUE}{Colors.BOLD}{'Domain':<35} {'IP Address':<20}{Colors.ENDC}")
            print(f"{Colors.OKCYAN}{'-'*55}{Colors.ENDC}")
            
            for result in sorted(self.found_subdomains, key=lambda x: x['subdomain']):
                print(f"{result['subdomain']:<35} {result['ip']:<20}")
        else:
            print(f"{Colors.WARNING}No subdomains found.{Colors.ENDC}")

def main():
    parser = argparse.ArgumentParser(
        description='Find subdomains of a target domain',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s -d example.com
  %(prog)s -d example.com -w wordlist.txt -t 100
  %(prog)s -d example.com -o results.json -v
        """
    )
    
    parser.add_argument('-d', '--domain', required=True, help='Target domain')
    parser.add_argument('-w', '--wordlist', help='Custom wordlist file')
    parser.add_argument('-t', '--threads', type=int, default=50, help='Number of threads (default: 50)')
    parser.add_argument('-o', '--output', help='Save results to JSON file')
    parser.add_argument('-v', '--verbose', action='store_true', help='Verbose output')
    
    args = parser.parse_args()
    
    try:
        # Validate domain
        if not args.domain:
            print(f"{Colors.FAIL}Error: Domain is required{Colors.ENDC}")
            sys.exit(1)
        
        # Create finder instance
        finder = SubdomainFinder(
            domain=args.domain,
            wordlist=args.wordlist,
            threads=args.threads,
            timeout=5,
            verbose=args.verbose
        )
        
        # Scan
        finder.scan()
        
        # Display results
        finder.display_results()
        
        # Save results if output file specified
        if args.output:
            finder.save_results(args.output)
    
    except KeyboardInterrupt:
        print(f"\n{Colors.WARNING}[!] Scan interrupted by user{Colors.ENDC}")
        sys.exit(0)
    except FileNotFoundError as e:
        print(f"{Colors.FAIL}Error: {str(e)}{Colors.ENDC}")
        sys.exit(1)
    except Exception as e:
        print(f"{Colors.FAIL}Error: {str(e)}{Colors.ENDC}")
        sys.exit(1)

if __name__ == '__main__':
    main()
