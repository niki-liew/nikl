raw = []
graw = []

word = ''
inString = False
debugMode = False

for i in open('test.nikl', 'rt'): 
    for j in i:
        if inString:
            word += j

            if j == '"':
                inString = False

        else:
            if j == ' ':
                graw.append(word)
                word = ''

            elif j == '\n':
                graw.append(word)
                graw.append('\n')
                word = ''

            elif j == ';':
                graw.append(word)
                graw.append(';')
                word = ''

            elif j == '"':
                word += '"'
                inString = True

            else:
                word += j

graw.append(word)

in_comment = False
in_comment_hard = False

for i in graw:
    if i == '//': in_comment = True
    if i == '\n': in_comment = False
    if i == '/*': in_comment_hard = True
    if i == '*/': in_comment_hard = False
    if in_comment == False and in_comment_hard == False and i != '*/': raw.append(i)

stack = []
onLine = 1
mathOps = ['+', '-', '*', '/', '==', '!', '<', '>', '<=', '>=']
numbers = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0']
keywords = [';', '{', '}', 'init', 'termout', 'if', 'else', 'while', 'break']
variables = []
functions = []

def error(line, msg):
    print('error on line ' + str(line) + ', ' + msg)

def math(line, lhs, rhs, op):
    val1 = 0; val1IsVar = False; val2 = 0; val2IsVar = False
    errors = False

    for i in variables:
        if i[0] == lhs: val1 = i[1]; val1IsVar = True
        if i[0] == rhs: val2 = i[1]; val2IsVar = True

    if val1IsVar == False: 
        if lhs.isnumeric(): val1 = int(lhs)
        else:
            if list(lhs)[0] == '-' and lhs[1:].isnumeric(): val1 = int(lhs)
            else: error(line, "math can only be done on numbers"); errors = True

    if val2IsVar == False: 
        if rhs.isnumeric(): val2 = int(rhs) 
        else:
            if list(rhs)[0] == '-' and rhs[1:].isnumeric(): val2 = int(rhs)
            else: error(line, "math can only be done on numbers"); errors = True

    if errors == False:
        if op == '+': return val1 + val2
        if op == '-': return val1 - val2
        if op == '*': return val1 * val2
        if op == '/': return val1 / val2

        if op == '==':
            if val1 == val2: return 1
            else: return 0

        if op == '!':
            if val1 != val2: return 1
            else: return 0

        if op == '<':
            if val1 < val2: return 1
            else: return 0

        if op == '>':
            if val1 > val2: return 1
            else: return 0

        if op == '>=':
            if val1 == val2: return 1
            else: return 0

        if op == '<=':
            if val1 == val2: return 1
            else: return 0

def strInStr(thing: list, string: str):
    return bool([i for i in thing if(i in string)])

def init(line, stack):
    name = stack[1]
    value = stack[2]

    nameAlrExists = False
    invalidName = False

    for i in variables: 
        if i[0] == name: nameAlrExists = True; break

    for i in functions:
        if i[0] == name: nameAlrExists = True; break

    for i in variables:
        if i[0] == value: value = i[1]; break

    if strInStr(mathOps, name) == True or strInStr(numbers, name) == True or name in keywords: invalidName = True

    if invalidName: error(line, "variable name " + name + " is unacceptable")
    else:
        if nameAlrExists: error(line, "variable name " + name + " already exists")
        else:
            if type(value) == str and value.isnumeric(): value = int(value)
            elif type(value) == str and value[1:].isnumeric() and list(value)[0] == '-': value = int(value)
            elif type(value) == str and '.' in value and inStrCheckNoOf('.', value) == 1 and inStrRem('.', value).isnumeric(): value = float(value)

            if type(value) != str: variables.append([name, value])
            else: variables.append([name, inStrRem('"', value)])

            cprint('var created with name ' + name + ' and val ' + str(value))

def inStrCheckNoOf(thing: str, string: str):
    count = 0
    for i in list(string):
        if i == thing: count += 1
    return count

def inStrRem(thing: str, string: str):
    word = ''
    for i in list(string):
        if i != thing: word += i
    return word

def inListRem(thing: object, array: list):
    temp = []
    for i in array:
        if i != thing: temp.append(i)
    return temp

def remUntilGet(thing: object, array: list):
    temp = []; contBe = True
    for i in array:
        if i != thing: contBe = False
        if contBe == False: temp.append(i)
    return temp

def varChangeValue(line, stack):
    exists = False
    
    name = stack[0]
    op = stack[1]

    if len(stack) < 3: value = '0'
    else: value = stack[2]

    for i in variables:
        if i[0] == name: exists = True; break

    if exists:
        if type(value) == str and value.isnumeric(): value = int(value)
        elif type(value) == str and value[1:].isnumeric() and list(value)[0] == '-': value = int(value)
        elif type(value) == str and '.' in value and inStrCheckNoOf('.', value) == 1 and inStrRem('.', value).isnumeric(): value = float(value)

        for i in variables:
            if i[0] == value: value = i[1]; break

        for i in variables:
            if i[0] == name:
                if type(value) != str:
                    if op == '=': i[1] = value; break
                    if op == '+=': i[1] += value; break
                    if op == '-=': i[1] -= value; break
                    if op == '*=': i[1] *= value; break
                    if op == '/=': i[1] /= value; break
                    if op == '++': i[1] += 1; break
                    if op == '--': i[1] -= 1; break

                else:
                    if op == '=': i[1] = inStrRem('"', value); break
                    if op == '+=': i[1] += inStrRem('"', value); break

    else: error(line, name + ' undefined')

def termout(line, stack):
    stuff = list(inStrRem('"', stack[1]))
    count = 0
    toPrint = ''
    gettingVarVal = False
    varName = ''

    while count < len(stuff):
        i = stuff[count]

        if gettingVarVal:
            varName += i

            for j in variables:
                if varName == j[0]: toPrint += str(j[1]); gettingVarVal = False

        else: 
            if i != '&' and i != '\\': toPrint += i

        if i == '&': gettingVarVal = True
        if i == '\\': 
            if stuff[count + 1] == '&': toPrint += '&'; stuff.pop(count + 1)
            elif stuff[count + 1] == 'n': toPrint += '\n'; stuff.pop(count + 1)
            else: toPrint += '\\'

        count += 1

    print(toPrint, end='')

def If(line, stack):
    can = stack[1]
    balls = stack.copy()
    noIfs = 0

    for i in stack: 
        if i == 'if': noIfs += 1

    noIfs -= 1

    for i in balls:
        if i == '{': break
        else: stack.pop(0)

    cprint('if done success ' + str(can))

    if can == 1: return (((len(stack)) + (noIfs * 2) - 1) * -1)
    else: return 0

def func(line, stack, count):
    name = stack[1] 

    nameAlrE = False
    invalidName = False

    for i in variables:
        if i[0] == name: nameAlrE = True; break

    for i in functions:
        if i[0] == name: nameAlrE = True; break

    if strInStr(mathOps, name) == True or strInStr(numbers, name) == True or name in keywords: invalidName = True

    if invalidName: error(line, "function name " + name + " is unacceptable")
    else:
        if nameAlrE: error(line, "function name " + name + " already exists")
        else:
            noIfs = 0

            for i in stack:
                if i == 'if': noIfs += 1

            functions.append([name, count - ((len(stack) + (noIfs * 2)) - 4) - 0])

            cprint('func made with name ' + name + ' and jump val of ' + str(count - ((len(stack) + (noIfs * 2)) - 4) - 0))

def runFunc(line, stack):
    for i in functions:
        if i[0] == stack[0]:
            cprint('func ran with jump val ' + str([i]))
            return i[1]

def cprint(msg):
    if debugMode: print('>>> ' + str(msg))

lraw = []

for i in raw:
    if i != '': 
        lraw.append(i)

count = 0
for i in lraw:
    cprint(str(count) + ' ' + i)
    count += 1

count = 0
ignoreSemi = False

noOC = 0
noCC = 0

loops = 0

shiftReg = []

while count < len(lraw):
    i = lraw[count]

    if i == '\n': onLine += 1

    stack = remUntilGet('\n', stack)

    if i == '{': stack.append(i); ignoreSemi = True; noOC += 1; cprint('observing possible func or if at ' + str(count))
    elif i == '}' and ignoreSemi:
        cprint('poss if or func closed at ' + str(count))
        noCC += 1

        stack.append(i)

        cprint('noOC ' + str(noOC) + ' noCC ' + str(noCC) + ' at ' + str(count))

        if noOC == noCC:
            ignoreSemi = False

            if len(shiftReg) > 0: count = shiftReg[0]; shiftReg.pop(0); cprint('shifted, count now ' + str(count))

            if len(stack) > 0 and stack[0] == 'if': count += If(onLine, stack); cprint('if ran with jump val ' + str(count))
            if len(stack) > 0 and stack[0] == 'initf': func(onLine, stack, count); cprint('creating func at ' + str(count))

            stack = []
            noCC = 0
            noOC = 0
    # elif i == '}' and ignoreSemi == False: stack = []; cprint('pos if or func closed with unkown usage at ' + str(count))
    elif i == ';' and ignoreSemi == False:
        cprint('; noted and commands will be run at ' + str(count))
        stack = inListRem('\n', stack)

        if len(stack) > 0:
            isFunc = False

            for i in functions:
                if i[0] == stack[0]:
                    isFunc == True
                    shiftReg.append(count)
                    noOC = 0
                    noCC = 0
                    count = runFunc(onLine, stack); cprint('running func at ' + str(count))
                    break

            if isFunc == False and len(stack) > 1:
                if stack[0] == 'init': init(onLine, stack); cprint('creating var at ' + str(count))
                elif stack[0] == 'termout': termout(onLine, stack); cprint('printing at ' + str(count))
                elif stack[0] not in keywords: varChangeValue(onLine, stack); cprint('changing val of var at ' + str(count))

        stack = []
    elif i in mathOps:
        if len(stack) > 1:
            rhs = stack.pop()
            lhs = stack.pop()

            stack.append(math(onLine, lhs, rhs, i)); cprint('doing math at ' + str(count))

    else: stack.append(i)

    count += 1