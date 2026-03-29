import subprocess, requests

def run_nmap(target):
    return subprocess.getoutput(f"nmap -F {target}")

def ip_intel(ip):
    try:
        data = requests.get(f"http://ip-api.com/json/{ip}").json()
        return f"📍 {data['city']}/{data['country']} | ISP: {data['isp']}"
    except: return "IP Bilgisi Alınamadı."
