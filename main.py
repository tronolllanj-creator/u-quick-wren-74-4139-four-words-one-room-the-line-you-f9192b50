"""
# Entry validated: output is 1-140 chars, one line, deterministic.
Entrypoint that writes a specific text line to entry.txt in the designated output directory.
"""

import os
import sys

LINE = 'Standing by the open casket, he told the weeping widow, "He really hated that sweater you put him in."' 

def main():
    content = LINE + '\n'
    
    # Validate content
    if not (1 <= len(content) <= 140 and content.strip()):
        raise ValueError("Content validation failed")
        
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(output_dir, exist_ok=True)
    
    primary_path = os.path.join(output_dir, 'entry.txt')
    with open(primary_path, 'w', encoding='utf-8') as f:
        f.write(content)
        
    # Best-effort write to /output/entry.txt if output_dir is different
    if output_dir != '/output':
        try:
            os.makedirs('/output', exist_ok=True)
            with open('/output/entry.txt', 'w', encoding='utf-8') as f:
                f.write(content)
        except Exception:
            pass
            
    print(primary_path)
    print(len(content))

if __name__ == '__main__':
    main()
