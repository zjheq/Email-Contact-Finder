import re, pyperclip, pprint

text = pyperclip.paste()

#Format to find for contact number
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
clipboard = []

#Combine all groups in 1 
def combine(found):
    changeList = []
    for group in found:
        matched = [i for i in group if i]
        final = "".join(matched)
        changeList.append(final)        
    
    return changeList

emailList = combine(foundE)
contactList = combine(foundC)

def showAll(finalList):
    try:
        for i in finalList:
            print(i)
    except Exception as e:
        print(f"Nothing Found. {e}")
        
print("Email Found:".center(20, "-"))
showAll(emailList)

    
print()
print("Contact Found:".center(20, "-"))
showAll(contactList)




for i in emailList, contactList:
    clipboard.append(i)
    
