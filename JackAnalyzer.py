import os
import sys
from JackTokenizer import JackTokenizer

def escape_xml(value):
    """Helper to convert special characters for XML compatibility."""
    return value.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')

def analyze_file(input_path):
    # Determine output filename (change .jack to T.xml)
    output_path = input_path.replace(".jack", "T_my.xml")
    
    tokenizer = JackTokenizer(input_path)
    
    with open(output_path, 'w') as f:
        f.write("<tokens>\n")
        
        while tokenizer.has_more_tokens():
            token_type, value = tokenizer.advance()
            
            # Escape the value if it's a symbol
            xml_value = escape_xml(value)
            
            # Write the XML line
            f.write(f"<{token_type}> {xml_value} </{token_type}>\n")
            
        f.write("</tokens>\n")
    
    print(f"Created: {output_path}")

if __name__ == "__main__":
    # List all files you want to process
    files_to_process = ["Main.jack", "SquareGame.jack"]
    
    for filename in files_to_process:
        if os.path.exists(filename):
            analyze_file(filename)
        else:
            print(f"Warning: {filename} not found in folder.")