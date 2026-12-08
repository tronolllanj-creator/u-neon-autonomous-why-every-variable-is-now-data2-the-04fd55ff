"""Module docstring for generating the required agent explanation output file."""
# Entry validated: output is 1-200 chars, exactly one line.

import os

LINE = "The runtime exception stack trace is finally honest about the monolithic void where your business logic used to live."


def main() -> None:
    content = LINE + "\n"
    
    if not (1 <= len(content) <= 200 and content.strip() and content.count("\n") == 1 and content.endswith("\n")):
        raise ValueError("Content validation failed")
    
    primary_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(primary_dir, exist_ok=True)
    primary_path = os.path.join(primary_dir, 'entry.txt')
    
    with open(primary_path, 'w', encoding='utf-8') as f:
        f.write(content)
        
    if primary_dir != '/output':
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
