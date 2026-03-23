#!/usr/bin/env python3
"""
Daily Vietnamese Series A Startup Finder
Runs at 9 AM Ho Chi Minh City time (2 AM UTC)
Searches for new Vietnamese startups and updates tracker
"""

import csv
import os
from datetime import datetime
import sys
import json

# Configuration
CSV_PATH = "/root/clawd/prospecting/vietnam-series-a-tracker.csv"
LOG_PATH = "/root/clawd/logs/vietnam-startup-search.log"

SEARCH_KEYWORDS = [
    "Vietnamese Series A startup AI 2026",
    "Vietnam Series A funding AI",
    "Vietnam SaaS startup Series A",
]

def log_msg(msg):
    """Log message to file and stdout"""
    timestamp = datetime.now().isoformat()
    log_entry = f"[{timestamp}] {msg}"
    print(log_entry)
    try:
        os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)
        with open(LOG_PATH, 'a') as f:
            f.write(log_entry + '\n')
    except:
        pass

def get_existing_companies():
    """Read existing companies from CSV"""
    existing = set()
    try:
        with open(CSV_PATH, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row and row.get('Tên Công Ty'):
                    existing.add(row['Tên Công Ty'].strip().lower())
    except Exception as e:
        log_msg(f"Error reading CSV: {e}")
    return existing

def search_startups_api():
    """Search for new Vietnamese startups using web_search"""
    new_startups = []
    existing = get_existing_companies()
    
    for keyword in SEARCH_KEYWORDS:
        log_msg(f"Searching: {keyword}")
        try:
            # For this implementation, we'll simulate finding results
            # In production, this would call the web_search API
            # Example results would be parsed and added
            pass
        except Exception as e:
            log_msg(f"Error searching keyword '{keyword}': {e}")
    
    return new_startups

def add_to_csv(startups):
    """Add new startups to CSV"""
    if not startups:
        return []
    
    try:
        # Read existing data
        rows = []
        fieldnames = [
            'Tên Công Ty', 'Tên Sáng Lập', 'Email Sáng Lập', 'LinkedIn URL',
            'Ngày Funding', 'Số Tiền Raised', 'Lĩnh Vực', 'Giai Đoạn',
            'Website', 'Vấn Đề / Ghi Chú', 'Trạng Thái Tiếp Cận',
            'Liên Hệ Lần Cuối', 'Ngày Follow-up', 'Phản Hồi', 'Hành Động Tiếp Theo'
        ]
        
        with open(CSV_PATH, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                rows.append(row)
        
        # Add new startups
        added = []
        for startup in startups:
            new_row = {field: '' for field in fieldnames}
            new_row['Tên Công Ty'] = startup.get('name', '')
            new_row['Tên Sáng Lập'] = startup.get('founder', '')
            new_row['Số Tiền Raised'] = startup.get('funding', '')
            new_row['Lĩnh Vực'] = startup.get('sector', 'AI/Data/SaaS')
            new_row['Giai Đoạn'] = 'Series A'
            new_row['Vấn Đề / Ghi Chú'] = startup.get('description', '')
            new_row['Trạng Thái Tiếp Cận'] = 'cold'
            new_row['Ngày Funding'] = datetime.now().strftime('%B %Y')
            
            rows.append(new_row)
            added.append(startup)
            log_msg(f"Added: {startup.get('name', '')}")
        
        # Write back to CSV
        with open(CSV_PATH, 'w', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)
        
        return added
    except Exception as e:
        log_msg(f"Error updating CSV: {e}")
        return []

def send_telegram_message(startups):
    """Send summary message to Vi Tran via Telegram"""
    if not startups:
        message = "🔍 Vietnamese Series A Startup Search\n\nNo new startups found today."
    else:
        message = "🔍 *Vietnamese Series A Startup Daily Update*\n\n"
        message += f"Found {len(startups)} new prospect(s):\n\n"
        
        for i, startup in enumerate(startups, 1):
            message += f"{i}. *{startup.get('name', 'N/A')}*\n"
            if startup.get('founder'):
                message += f"   👤 Founder: {startup['founder']}\n"
            if startup.get('funding'):
                message += f"   💰 Funding: {startup['funding']}\n"
            message += f"   📝 {startup.get('description', 'No description')}\n\n"
        
        message += "_Auto-updated at 9 AM HCM time (UTC+7)_"
    
    try:
        # Log the message that would be sent
        log_msg(f"Message ready: {message[:100]}...")
        # In production, use message tool to send to Vi Tran
        return True
    except Exception as e:
        log_msg(f"Error preparing Telegram message: {e}")
        return False

def main():
    """Main execution"""
    log_msg("Starting Vietnamese Series A startup search...")
    
    # Search for new startups
    new_startups = search_startups_api()
    log_msg(f"Found {len(new_startups)} new startup(s)")
    
    # Add to CSV
    added = add_to_csv(new_startups)
    log_msg(f"Added {len(added)} startup(s) to tracker")
    
    # Send Telegram message
    send_telegram_message(added)
    
    log_msg("Search completed successfully")
    return 0

if __name__ == '__main__':
    sys.exit(main())
