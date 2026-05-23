# Subdomain Finder 🔍

A fast and efficient subdomain discovery tool for Linux systems. Perfect for security researchers, penetration testers, and system administrators.

## Features

✨ **Fast Enumeration** - Multi-threaded DNS lookups for rapid subdomain discovery
🎯 **Easy to Use** - Simple command-line interface with sensible defaults
📊 **Flexible Output** - Save results to JSON for further analysis
🔧 **Customizable** - Use your own wordlists or the built-in common subdomains
🚀 **Lightweight** - Minimal dependencies, runs efficiently on any Linux system

## Requirements

- Python 3.6+
- Linux/Unix based system (macOS supported)

## Installation

### Option 1: Clone from GitHub

```bash
git clone https://github.com/yourusername/subdomain-finder.git
cd subdomain-finder
chmod +x subdomain_finder.py
```

### Option 2: Direct Download

```bash
wget https://raw.githubusercontent.com/yourusername/subdomain-finder/main/subdomain_finder.py
chmod +x subdomain_finder.py
```

## Dependencies

```bash
pip install requests
```

Or install all dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

```bash
python3 subdomain_finder.py -d example.com
```

### With Custom Wordlist

```bash
python3 subdomain_finder.py -d example.com -w wordlist.txt
```

### With Multiple Threads

```bash
python3 subdomain_finder.py -d example.com -t 100
```

### Save Results to JSON

```bash
python3 subdomain_finder.py -d example.com -o results.json
```

### Verbose Output

```bash
python3 subdomain_finder.py -d example.com -v
```

### All Options Combined

```bash
python3 subdomain_finder.py -d example.com -w wordlist.txt -t 100 -o results.json -v
```

## Command-Line Options

| Option | Short | Description | Default |
|--------|-------|-------------|---------|
| `--domain` | `-d` | Target domain (required) | - |
| `--wordlist` | `-w` | Custom wordlist file | Built-in list |
| `--threads` | `-t` | Number of threads | 50 |
| `--output` | `-o` | Output JSON file | None |
| `--verbose` | `-v` | Verbose output | False |

## Wordlist Format

Wordlists should contain one subdomain per line:

```
www
mail
ftp
api
admin
dev
staging
```

## Output Format

Results are displayed in a formatted table and optionally saved as JSON:

```json
[
  {
    "subdomain": "www.example.com",
    "ip": "192.0.2.1",
    "timestamp": "2024-01-15T10:30:45.123456"
  },
  {
    "subdomain": "api.example.com",
    "ip": "192.0.2.2",
    "timestamp": "2024-01-15T10:30:46.234567"
  }
]
```

## Examples

### Scan a domain with default settings

```bash
$ python3 subdomain_finder.py -d google.com
```

### Use a professional wordlist with 200 threads

```bash
$ python3 subdomain_finder.py -d github.com -w /path/to/wordlist.txt -t 200
```

### Get verbose output and save results

```bash
$ python3 subdomain_finder.py -d microsoft.com -v -o scan_results.json
```

## Performance Tips

1. **Increase threads** for faster scanning on powerful systems:
   ```bash
   python3 subdomain_finder.py -d example.com -t 200
   ```

2. **Use a quality wordlist** - More entries = more comprehensive results:
   - SecLists: https://github.com/danielmiessler/SecLists
   - Lots-of-Subdomains: https://github.com/rbsec/dnscan/blob/master/subdomains.txt

3. **Monitor network** - Check your system's network load

## Built-in Subdomain List

The tool includes 45+ common subdomains by default:
- www, mail, ftp, localhost, webmail, smtp, pop
- ns1, ns2, cpanel, whm, autodiscover, autoconfig
- admin, api, app, blog, cdn, dev, staging, test
- beta, demo, images, static, download, uploads, files
- docs, help, shop, store, support, contact
- secure, vpn, dns, cache, proxy, search
- video, media, stream, git, jenkins
- monitoring, status, dashboard, analytics
- auth, login, signin, register, account, profile

## Troubleshooting

### "Permission denied" error

Make the script executable:
```bash
chmod +x subdomain_finder.py
```

### "No module named 'requests'"

Install the requests module:
```bash
pip install requests
```

### Getting slow results

- Increase the number of threads: `-t 200`
- Use a faster DNS resolver
- Check your internet connection
- Try a more targeted wordlist

### Domain not found

- Verify the domain name is correct
- Check your DNS connectivity: `nslookup example.com`
- The domain might have DNS security filters enabled

## Legal & Ethical Notice

⚠️ **Important**: This tool is designed for authorized security testing and research only.

- Always obtain written permission before scanning domains you do not own
- Use responsibly and respect server resources
- Do not use for unauthorized access or network abuse
- Comply with all applicable laws and regulations
- The author assumes no responsibility for misuse

## Contributing

Contributions are welcome! Feel free to:
- Report bugs as GitHub issues
- Suggest new features
- Submit pull requests
- Improve documentation

## License

MIT License - See LICENSE file for details

## Author

Your Name (@yourusername)

## Support

If you encounter issues:

1. Check the [Troubleshooting](#troubleshooting) section
2. Review existing GitHub issues
3. Create a new issue with detailed information:
   - Command you ran
   - Error message
   - Python version
   - Linux distribution

## Disclaimer

This tool is provided for educational and authorized security testing purposes only. Users are responsible for ensuring they have proper authorization before scanning any domain. Unauthorized access to computer systems is illegal.

---

**Happy hunting! 🔍**
