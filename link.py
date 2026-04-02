import pyperclip, re
from functions import combine, showAll

text = pyperclip.paste()

linkFormat = re.compile(r"""
    https?://                    
    (?:[a-zA-Z0-9-]+\.)+        
    [a-zA-Z]{2,}                
    (?:/[a-zA-Z0-9./?=&-]*)?     
    """, re.VERBOSE)


find = linkFormat.findall(text)

final = combine(find)
showAll(final)

