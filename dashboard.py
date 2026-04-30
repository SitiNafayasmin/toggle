"""
Dashboard untuk monitor bot performance
Run: python dashboard.py
"""

import csv
import os
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Dict


class BotDashboard:
    """Simple dashboard untuk monitor bot"""
    
    def __init__(self, csv_file: str = "toggle_codes.csv"):
        self.csv_file = csv_file
    
    def clear_screen(self):
        """Clear terminal"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def read_data(self) -> List[Dict]:
        """Read CSV data"""
        if not Path(self.csv_file).exists():
            return []
        
        try:
            with open(self.csv_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                return list(reader)
        except:
            return []
    
    def get_stats(self, data: List[Dict]) -> Dict:
        """Calculate statistics - Pure code format"""
        if not data:
            return {
                "total": 0,
                "latest": None,
            }
        
        total = len(data)
        
        return {
            "total": total,
            "latest": data[-1] if data else None,
        }
    
    def display(self):
        """Display dashboard"""
        self.clear_screen()
        
        print("""
        ╔════════════════════════════════════════════════════════╗
        ║      Toggle VPN Airdrop Bot - Live Dashboard           ║
        ╚════════════════════════════════════════════════════════╝
        """)
        
        data = self.read_data()
        stats = self.get_stats(data)
        
        if data:
            print(f"""
        📊 STATISTICS:
        ├─ Total Codes:        {stats['total']}
        └─ Latest Code:        {stats['latest'].get('Code', 'N/A') if stats['latest'] else 'N/A'}
        
        📝 LAST 5 CODES:
        """)
            
            for i, d in enumerate(reversed(data[-5:]), 1):
                status_icon = "✓" if d.get('Status') == 'SUCCESS' else "✗"
                print(f"        {i}. {status_icon} {d['Code']:<30} ({d['Timestamp']})")
            
            print(f"""
        📁 OUTPUcode = d.get('Code', 'N/A')
                print(f"        {i}. {code}
        """)
        else:
            print("""
        ℹ️  No data yet. Run bot_toggle.py to start generating codes.
        """)
        
        print("        Press Ctrl+C to exit, or wait for auto-refresh...")
    
    def run_live(self, refresh_interval: int = 5):
        """Run dashboard dengan auto-refresh"""
        try:
            while True:
                self.display()
                time.sleep(refresh_interval)
        except KeyboardInterrupt:
            print("\n\n        Dashboard stopped.")


if __name__ == "__main__":
    dashboard = BotDashboard()
    
    # Jika argument "live" diberikan, jalankan live mode
    if len(sys.argv) > 1 and sys.argv[1] == "live":
        refresh_rate = int(sys.argv[2]) if len(sys.argv) > 2 else 5
        print(f"Starting live dashboard (refresh: {refresh_rate}s)...")
        time.sleep(1)
        dashboard.run_live(refresh_rate)
    else:
        dashboard.display()
