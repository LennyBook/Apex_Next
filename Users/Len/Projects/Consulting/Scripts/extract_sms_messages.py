#!/usr/bin/env python3
"""
Extract recent SMS messages from iMessage HTML exports
Creates readable markdown logs for 2024-2025 messages
"""

import re
import sys
from pathlib import Path
from html.parser import HTMLParser
from datetime import datetime

class MessageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.messages = []
        self.current_message = {}
        self.in_message = False
        self.in_timestamp = False
        self.in_sender = False
        self.in_text = False
        self.current_data = []
        
    def handle_starttag(self, tag, attrs):
        attrs_dict = dict(attrs)
        
        if tag == 'div' and attrs_dict.get('class') == 'message':
            self.in_message = True
            self.current_message = {'sender': '', 'timestamp': '', 'text': ''}
            
        elif self.in_message:
            if tag == 'span' and attrs_dict.get('class') == 'timestamp':
                self.in_timestamp = True
            elif tag == 'span' and attrs_dict.get('class') == 'sender':
                self.in_sender = True
            elif tag == 'p' and 'class' not in attrs_dict:
                self.in_text = True
                
    def handle_endtag(self, tag):
        if tag == 'div' and self.in_message:
            if self.current_message.get('timestamp'):
                self.messages.append(self.current_message.copy())
            self.in_message = False
            self.current_message = {}
            
        elif tag == 'span':
            if self.in_timestamp:
                self.in_timestamp = False
            elif self.in_sender:
                self.in_sender = False
                
        elif tag == 'p' and self.in_text:
            self.in_text = False
            
    def handle_data(self, data):
        data = data.strip()
        if not data:
            return
            
        if self.in_timestamp:
            # Extract date from timestamp
            match = re.search(r'([A-Z][a-z]{2} \d{1,2}, \d{4}\s+\d{1,2}:\d{2}:\d{2} [AP]M)', data)
            if match:
                self.current_message['timestamp'] = match.group(1)
                
        elif self.in_sender:
            self.current_message['sender'] = data
            
        elif self.in_text:
            if self.current_message.get('text'):
                self.current_message['text'] += ' ' + data
            else:
                self.current_message['text'] = data

def extract_recent_messages(html_file, start_year=2024):
    """Extract messages from start_year onwards"""
    parser = MessageParser()
    
    with open(html_file, 'r', encoding='utf-8') as f:
        content = f.read()
        parser.feed(content)
    
    # Filter for recent messages
    recent_messages = []
    for msg in parser.messages:
        if msg.get('timestamp'):
            try:
                # Parse the timestamp
                dt = datetime.strptime(msg['timestamp'], '%b %d, %Y %I:%M:%S %p')
                if dt.year >= start_year:
                    recent_messages.append(msg)
            except:
                pass
                
    return recent_messages

def format_as_markdown(messages, client_name):
    """Format messages as readable markdown"""
    if not messages:
        return f"# {client_name} - SMS Communication Log\n\nNo messages found for 2024-2025.\n"
    
    md = f"# {client_name} - SMS Communication Log (2024-2025)\n\n"
    md += f"**Total Messages:** {len(messages)}\n"
    md += f"**Date Range:** {messages[0]['timestamp']} to {messages[-1]['timestamp']}\n\n"
    md += "---\n\n"
    
    current_date = None
    for msg in messages:
        # Extract just the date
        date_match = re.match(r'([A-Z][a-z]{2} \d{1,2}, \d{4})', msg['timestamp'])
        if date_match:
            msg_date = date_match.group(1)
            if msg_date != current_date:
                current_date = msg_date
                md += f"\n## {current_date}\n\n"
        
        time_match = re.search(r'(\d{1,2}:\d{2}:\d{2} [AP]M)', msg['timestamp'])
        time_str = time_match.group(1) if time_match else ''
        
        sender = msg.get('sender', 'Unknown')
        text = msg.get('text', '').strip()
        
        if text:
            md += f"**{time_str}** - {sender}:\n> {text}\n\n"
    
    return md

def main():
    if len(sys.argv) < 4:
        print("Usage: python3 extract_sms_messages.py <html_file> <client_name> <output_file>")
        sys.exit(1)
    
    html_file = sys.argv[1]
    client_name = sys.argv[2]
    output_file = sys.argv[3]
    
    print(f"Extracting messages from {html_file}...")
    messages = extract_recent_messages(html_file)
    
    print(f"Found {len(messages)} messages from 2024-2025")
    
    markdown = format_as_markdown(messages, client_name)
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(markdown)
    
    print(f"Saved to {output_file}")

if __name__ == '__main__':
    main()
