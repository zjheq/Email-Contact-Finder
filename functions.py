#Combine all groups in 1 
def combine(found):
    changeList = []
    for group in found:
        matched = [i for i in group if i]
        final = "".join(matched)
        changeList.append(final)        
    
    return changeList



def showAll(finalList):
    try:
        for i in finalList:
            print(i)
            
            
    except Exception as e:
        print(f"Nothing Found. {e}")
        