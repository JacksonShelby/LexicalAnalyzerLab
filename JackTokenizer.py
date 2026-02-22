import re

class JackTokenizer:
    def __init__(self, input_file):
        with open(input_file, 'r') as f:
            self.content = f.read()
        
        self.clean_content()
        self.tokens = []
        self.tokenize()

    def clean_content(self):
        # Remove comments
        self.content = re.sub(r'/\*.*?\*/', '', self.content, flags=re.DOTALL)
        self.content = re.sub(r'//.*', '', self.content)

    def tokenize(self):
        # Define the patterns for each token type
        keywords = r'(?P<keyword>class|constructor|function|method|field|static|var|int|char|boolean|void|true|false|null|this|let|do|if|else|while|return)'
        symbols = r'(?P<symbol>[\[\]\(\)\{\}\.,;\+\-\*\/\&|<>=~])'
        integer_constants = r'(?P<integerConstant>\d+)'
        string_constants = r'(?P<stringConstant>"[^"\n]*")'
        identifiers = r'(?P<identifier>[a-zA-Z_][a-zA-Z_0-9]*)'

        # Combine all patterns into one "Master Pattern"
        master_pattern = f"{keywords}|{symbols}|{integer_constants}|{string_constants}|{identifiers}"
        
        for match in re.finditer(master_pattern, self.content):
            token_type = match.lastgroup
            token_value = match.group(token_type)
            
            # Clean up strings by removing quotes
            if token_type == 'stringConstant':
                token_value = token_value.replace('"', '')
                
            self.tokens.append((token_type, token_value))

        def has_more_tokens(self):
            return len(self.tokens) > 0

        def advance(self):
            return self.tokens.pop(0) # Grabs the first token in the list
        
        