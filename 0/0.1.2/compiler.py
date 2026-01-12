import manip, commands
code = open("test.nikl", "rt")
raw = []
for i in code:
    for j in i:
        raw.append(j)
lraw = []
word = ''
inString = False
for i in raw:
    if inString:
        if i == '"': inString = False; lraw.append(word); word = ''
        else: word += i
    else:
        if i == '"': inString = True
        elif i == ' ': lraw.append(word); word = ''
        elif i == ';': lraw.append(word); word = ''; lraw.append(i)
        elif i == '\n': lraw.append(word); word = ''; lraw.append(i)
        else: word += i
lraw.append(word)
llraw = []
inComment = False
inCommentLong = False
numberOfEnters = 0
for i in lraw:
    if inComment:
        if i == '\n': inComment = False
    elif inCommentLong:
        if i == '\n': numberOfEnters += 1
        if i == '*/': inCommentLong = False
    else:
        if numberOfEnters != 0: 
            while numberOfEnters > 0: llraw.append('\n'); numberOfEnters -= 1 
        if i == '//': inComment = True
        elif i == '/*': inCommentLong = True
        else: llraw.append(i)
llraw = manip.inListRemove('', llraw)

stack = []
line = 1
count = 0

shiftReg = []

variables = []
functions = []

# for i in llraw:
#     print(count, i)
#     count += 1

count = 0

for i in llraw:
    if i == 'function' or len(stack) > 0 and stack[0] == 'function': stack.append(i)

    if i == '\n': line += 1
    if i == ';': stack = []
    elif len(stack) != 0 and i == '{' and stack[0] == 'function': functions = commands.createFunction(line, manip.inListRemove('\n', stack), functions, count); stack = []

    count += 1

hasMain = False
for i in functions:
    if i[0] == 'main': count = i[1]; hasMain = True

if hasMain == False: print('error, no main function detected. enter to exit ', end=''); input(); quit()

stack = []
line = 1
inFunc = ['main']
retVal = 0

noO = 0
noC = 0

ifCount = []
ifLast = -1

while count < len(llraw):
    i = llraw[count]

    stack.append(i)
    stack = manip.inListRemove('\n', stack)

    print(stack)

    if i == '\n': line += 1
    elif i == ';':
        commandDone = False
        if len(stack) >= 3:
            if stack[0] == 'return':
                if len(shiftReg) > 0: retVal = stack[1]; count = shiftReg.pop(); inFunc.pop(); stack.append(retVal); commandDone = True
                else: quit()
            elif stack[0] == 'print': commands.printing(line, stack, variables, inFunc); commandDone = True
            elif any(sublist and sublist[1] == stack[0] for sublist in variables): variables = commands.varChangeVal(line, stack, variables, inFunc); commandDone = True
        if len(stack) >= 4:
            if stack[0] == 'public' or stack[0] == 'private': variables = commands.createVariables(line, stack, variables, inFunc); commandDone = True
        if commandDone: stack = []
    elif i == 'if': 
        if ifLast != -1: ifLast = count
        ifCount.append(count)
    elif i == '{': noO += 1
    elif i == '}':
        noC += 1
        print(noO, noC)
        print(stack)
        if stack[0] == 'if' and stack[1] == 1 and noO == noC: 
            act = ifCount.pop(0)
            noO = 0
            noC = 0
            while act < len(llraw):
                j = llraw[act]
                if j == '{': count = act; stack = []; break
                act += 1
        # else: stack = []
    elif i in commands.mathOps: stack = commands.math(line, stack)
    elif i == 'input': stack.pop(); stack.append(input())
    else:
        if i != stack[0]:
            for j in variables:
                if j[1] == i:
                    stack.pop(); stack.append(j[2]); break
        for j in functions:
            if j[0] == manip.removeThingBullDoze(i, '('): 
                if len(shiftReg) == 0: shiftReg.append(count + 2)
                elif shiftReg[-1] != count + 2: shiftReg.append(count + 2)
                if len(inFunc) == 0: inFunc.append(j[0])
                elif inFunc[-1] != count + 2: inFunc.append(j[0])
                count = j[1] - 1
                stack = []
                break

    count += 1