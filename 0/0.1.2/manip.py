def inListRemove(item: object, array: list):
    result = []
    for i in array: 
        if i != item: result.append(i)
    return result

def inListRemoveUntil(item: object, array: list):
    result = array.copy()
    for i in array: 
        if i == item: result.pop(0)
        if i != item: break
    return result

def inListNumberOf(item: object, array: list):
    result = 0
    for i in list(array):
        if i == item: result += 1
    return result

def listToStr(array: list):
    result = ''
    for i in array: result += str(i)
    return result

def getThingInStringInList(string: str, array: list):
    for i in array:
        for j in list(string):
            if j == i: return 1
    return 0

def getThingInStringInList2DLiteral(string: str, array: list, key: int):
    for i in array:
        if i[key] == string: return 1
    return 0

def isfloat(num):
    try:
        float(num)
        return True
    except ValueError:
        return False
    
def getStringReturnIntOrFloat(thing: str):
    if type(thing) == str and thing.isnumeric(): return int(thing)
    elif type(thing) == str and isfloat(thing): return float(thing)
    else: return thing

def removeThingBullDoze(string: str, thing: str):
    inThing = False
    result = ''
    for i in list(string):
        if i == thing: inThing = True
        if inThing == False: result += i
    return result