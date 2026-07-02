import argparse
import requests

def print_banner():
    """Prints the BlindSeek ASCII art banner"""
    banner = """
██████╗ ██╗     ██╗███╗   ██╗██████╗ ███████╗███████╗███████╗██╗  ██╗
██╔══██╗██║     ██║████╗  ██║██╔══██╗██╔════╝██╔════╝██╔════╝██║ ██╔╝
██████╔╝██║     ██║██╔██╗ ██║██║  ██║███████╗█████╗  █████╗  █████╔╝ 
██╔══██╗██║     ██║██║╚██╗██║██║  ██║╚════██║██╔══╝  ██╔══╝  ██╔═██╗ 
██████╔╝███████╗██║██║ ╚████║██████╔╝███████║███████╗███████╗██║  ██╗
╚═════╝ ╚══════╝╚═╝╚═╝  ╚═══╝╚═════╝ ╚══════╝╚══════╝╚══════╝╚═╝  ╚═╝
Automated SQLi Database Fingerprinting & Behavioral Analysis Engine 
Current Version: v1.0.0 (Beta) """
    print(banner)

def main():
    
    #1. BANNER
    print_banner()

    # 2. Argument Parser
    parser = argparse.ArgumentParser(description="BlindSeek SQLi Fingerprinting")
    parser.add_argument("-u", "--url", required=True, help="Target URL")
    args = parser.parse_args()
    print("")

    # 3. HTTP Request Logic
    print(f"[*] Targeting: {args.url}")
    
    try:
        # We use a custom header to look like a real browser
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
        response = requests.get(args.url, headers=headers, timeout=10)
        
        
        print(f"[+] Connection successful! Status code: {response.status_code}")
        print(f"[+] Response size: {len(response.content)} bytes")
        
    except Exception as e:
        print(f"[-] Error connecting to target: {e}")

if __name__ == "__main__":
    main()