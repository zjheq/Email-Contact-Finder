import re, pyperclip, functions

text = pyperclip.paste()

#Format to find for contact number. (Need some tweaking)
contact = re.compile(r"""
    (\+?\d{1,3})?
    [\s-]?
    (\d{1,3})
    [\s-]?
    (\d{3})
    [\s-]?
    (\d{3})?
    [\s-]?
    (\d{4})             
    """, re.VERBOSE)

#Format to find for email
email = re.compile(r"""(
    [a-zA-Z0-9._%+-]+            
    @
    [a-zA-Z0-9.-]+    
    \.[a-zA-Z]{2,4}
    ) """, re.VERBOSE)

#find all that matched the format
foundE = email.findall(text)
foundC = contact.findall(text)

#list for matched format
emailList = []
contactList = []



emailList = functions.combine(foundE)
contactList = functions.combine(foundC)

print("Email Found:".center(20, "-"))
functions.showAll(emailList)

    
print()
print("Contact Found:".center(20, "-"))
functions.showAll(contactList)


clipboard = "\n".join(emailList + contactList)
    
print("\nCopied in clipboard!")
pyperclip.copy(clipboard)
