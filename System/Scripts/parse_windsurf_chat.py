#!/usr/bin/env python3
"""
Parse extracted Windsurf chats to identify user vs AI messages.
Handles both Windsurf and Grok chat formats.
"""

import re
from pathlib import Path
from datetime import datetime
import argparse


class ChatParser:
    """Parse and structure chat exports."""
    
    def __init__(self):
        self.messages = []
        
    def parse_windsurf_chat(self, content: str):
        """
        Parse Windsurf chat format.
        
        Windsurf doesn't clearly mark user vs AI, so we use heuristics:
        - "Feedback submitted" indicates end of AI response
        - Questions/short statements likely user
        - Long explanations likely AI
        """
        lines = content.split('\n')
        current_message = []
        current_type = None
        
        for line in lines:
            # Skip YAML frontmatter
            if line.strip() in ['---', '']:
                continue
            if line.startswith('source:') or line.startswith('extracted:') or line.startswith('chunk_number:'):
                continue
            if line.startswith('# Windsurf Chat'):
                continue
                
            # Detect message boundaries
            if 'Feedback submitted' in line:
                # End of AI message
                if current_message:
                    self.messages.append({
                        'type': 'ai',
                        'content': '\n'.join(current_message).strip()
                    })
                    current_message = []
                continue
            
            # Heuristic: Short questions are likely user
            if line.strip().endswith('?') and len(line.strip()) < 200:
                # Save previous message
                if current_message:
                    self.messages.append({
                        'type': 'ai' if current_type == 'ai' else 'user',
                        'content': '\n'.join(current_message).strip()
                    })
                # Start new user message
                current_message = [line]
                current_type = 'user'
            else:
                current_message.append(line)
                if current_type is None:
                    current_type = 'ai'  # Default to AI for long content
        
        # Save last message
        if current_message:
            self.messages.append({
                'type': current_type or 'ai',
                'content': '\n'.join(current_message).strip()
            })
    
    def parse_grok_chat(self, content: str):
        """
        Parse Grok chat format (.txt files).
        
        Grok format typically has clear markers like:
        - "You:" or "User:" for user messages
        - "Grok:" or "Assistant:" for AI messages
        """
        lines = content.split('\n')
        current_message = []
        current_type = None
        
        for line in lines:
            # Detect message markers
            if line.startswith('You:') or line.startswith('User:'):
                # Save previous message
                if current_message and current_type:
                    self.messages.append({
                        'type': current_type,
                        'content': '\n'.join(current_message).strip()
                    })
                # Start new user message
                current_message = [line.split(':', 1)[1].strip() if ':' in line else '']
                current_type = 'user'
            elif line.startswith('Grok:') or line.startswith('Assistant:'):
                # Save previous message
                if current_message and current_type:
                    self.messages.append({
                        'type': current_type,
                        'content': '\n'.join(current_message).strip()
                    })
                # Start new AI message
                current_message = [line.split(':', 1)[1].strip() if ':' in line else '']
                current_type = 'ai'
            else:
                current_message.append(line)
        
        # Save last message
        if current_message and current_type:
            self.messages.append({
                'type': current_type,
                'content': '\n'.join(current_message).strip()
            })
    
    def to_markdown(self, include_metadata=True):
        """Convert parsed messages to clean markdown."""
        output = []
        
        if include_metadata:
            output.append(f"# Parsed Chat Export")
            output.append(f"**Parsed:** {datetime.now().isoformat()}")
            output.append(f"**Total Messages:** {len(self.messages)}")
            output.append(f"**User Messages:** {sum(1 for m in self.messages if m['type'] == 'user')}")
            output.append(f"**AI Messages:** {sum(1 for m in self.messages if m['type'] == 'ai')}")
            output.append("\n---\n")
        
        for i, msg in enumerate(self.messages, 1):
            if msg['type'] == 'user':
                output.append(f"## 👤 User Message {i}")
            else:
                output.append(f"## 🤖 AI Response {i}")
            
            output.append("")
            output.append(msg['content'])
            output.append("\n---\n")
        
        return '\n'.join(output)
    
    def to_json(self):
        """Convert to JSON format."""
        import json
        return json.dumps({
            'parsed_at': datetime.now().isoformat(),
            'total_messages': len(self.messages),
            'messages': self.messages
        }, indent=2)
    
    def extract_code_blocks(self):
        """Extract all code blocks from messages."""
        code_blocks = []
        
        for i, msg in enumerate(self.messages):
            # Find code blocks (```language ... ```)
            pattern = r'```(\w+)?\n(.*?)```'
            matches = re.findall(pattern, msg['content'], re.DOTALL)
            
            for lang, code in matches:
                code_blocks.append({
                    'message_num': i + 1,
                    'message_type': msg['type'],
                    'language': lang or 'unknown',
                    'code': code.strip()
                })
        
        return code_blocks
    
    def extract_decisions(self):
        """Extract key decisions and insights."""
        decisions = []
        
        keywords = [
            'decided', 'decision', 'chose', 'selected',
            'important', 'critical', 'key insight',
            'recommendation', 'should', 'must'
        ]
        
        for i, msg in enumerate(self.messages):
            content_lower = msg['content'].lower()
            
            for keyword in keywords:
                if keyword in content_lower:
                    # Extract sentence containing keyword
                    sentences = msg['content'].split('.')
                    for sentence in sentences:
                        if keyword in sentence.lower():
                            decisions.append({
                                'message_num': i + 1,
                                'message_type': msg['type'],
                                'keyword': keyword,
                                'context': sentence.strip()
                            })
        
        return decisions


def main():
    parser = argparse.ArgumentParser(description="Parse chat exports")
    parser.add_argument('input_file', help='Input chat file')
    parser.add_argument('--format', choices=['windsurf', 'grok', 'auto'], default='auto',
                       help='Chat format (default: auto-detect)')
    parser.add_argument('--output', help='Output file (default: input_parsed.md)')
    parser.add_argument('--extract-code', action='store_true',
                       help='Extract code blocks to separate file')
    parser.add_argument('--extract-decisions', action='store_true',
                       help='Extract decisions to separate file')
    
    args = parser.parse_args()
    
    # Read input
    input_path = Path(args.input_file)
    with open(input_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Detect format
    if args.format == 'auto':
        if 'Feedback submitted' in content or 'source: Windsurf' in content:
            format_type = 'windsurf'
        elif 'You:' in content or 'Grok:' in content:
            format_type = 'grok'
        else:
            format_type = 'windsurf'  # Default
        print(f"Auto-detected format: {format_type}")
    else:
        format_type = args.format
    
    # Parse
    chat_parser = ChatParser()
    if format_type == 'windsurf':
        chat_parser.parse_windsurf_chat(content)
    else:
        chat_parser.parse_grok_chat(content)
    
    print(f"Parsed {len(chat_parser.messages)} messages")
    
    # Output
    output_path = args.output or input_path.with_stem(input_path.stem + '_parsed')
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(chat_parser.to_markdown())
    
    print(f"✓ Saved parsed chat: {output_path}")
    
    # Extract code blocks
    if args.extract_code:
        code_blocks = chat_parser.extract_code_blocks()
        code_path = input_path.with_stem(input_path.stem + '_code')
        with open(code_path, 'w', encoding='utf-8') as f:
            f.write(f"# Code Blocks Extracted\n\n")
            for block in code_blocks:
                f.write(f"## Message {block['message_num']} ({block['message_type']})\n")
                f.write(f"**Language:** {block['language']}\n\n")
                f.write(f"```{block['language']}\n{block['code']}\n```\n\n")
        print(f"✓ Extracted {len(code_blocks)} code blocks: {code_path}")
    
    # Extract decisions
    if args.extract_decisions:
        decisions = chat_parser.extract_decisions()
        decisions_path = input_path.with_stem(input_path.stem + '_decisions')
        with open(decisions_path, 'w', encoding='utf-8') as f:
            f.write(f"# Key Decisions and Insights\n\n")
            for decision in decisions:
                f.write(f"- **Message {decision['message_num']}** ({decision['message_type']}): ")
                f.write(f"{decision['context']}\n")
        print(f"✓ Extracted {len(decisions)} decisions: {decisions_path}")


if __name__ == "__main__":
    main()
