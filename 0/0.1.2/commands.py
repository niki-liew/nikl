import manip
mathOps = ['+', '-', '*', '/', '==', '!', '>', '<', '>=', '<=']
varOps = ['=', '+=', '-=', '*=', '/=', '++', '--']
keywords = ['function', 'print', 'public', 'private', 'string', 'integer', 'array', 'input']
def error(line: int, msg: str): print('error at line ' + str(line) + ', ' + msg + '. enter to exit ', end=''); input(); quit()
def math(line: int, stack: list):
    op = str(stack.pop())
    rhs = stack.pop()
    lhs = stack.pop()
    validVals = True
    if type(manip.getStringReturnIntOrFloat(lhs)) != str: lhs = manip.getStringReturnIntOrFloat(lhs)
    else: error(line, 'math cannot be done on "' + lhs + '"'); validVals = False
    if type(manip.getStringReturnIntOrFloat(rhs)) != str: rhs = manip.getStringReturnIntOrFloat(rhs)
    else: error(line, 'math cannot be done on "' + lhs + '"'); validVals = False
    if validVals:
        if op == '+': stack.append(lhs + rhs)
        if op == '-': stack.append(lhs - rhs)
        if op == '*': stack.append(lhs * rhs)
        if op == '/': stack.append(lhs / rhs)
        if op == '==': 
            if lhs == rhs: stack.append(1)
            else: stack.append(0)
        if op == '!':
            if lhs != rhs: stack.append(1)
            else: stack.append(0)
        if op == '>':
            if lhs > rhs: stack.append(1)
            else: stack.append(0)
        if op == '<':
            if lhs < rhs: stack.append(1)
            else: stack.append(0)
        if op == '>=':
            if lhs >= rhs: stack.append(1)
            else: stack.append(0)
        if op == '<=':
            if lhs <= rhs: stack.append(1)
            else: stack.append(0)
    return stack
def createFunction(line: int, stack: list, functions: list, count: int):
    stack.pop()
    name = manip.removeThingBullDoze(stack.pop(), '(')
    nameExists = False
    invalideName = False
    for i in functions:
        if i[0] == name: nameExists = True; break
    if name in keywords: invalideName = True
    if type(manip.getStringReturnIntOrFloat(name)) != str: invalideName = True
    if nameExists: error(line, 'the function "' + name + '" already exists')
    else:
        if invalideName: error(line, 'the function name "' + name + '" is unacceptable')
        else: functions.append([name, count + 1])
    return functions
def createVariables(line: int, stack: list, variables: list, inFunc: list):
    stack.pop()
    value = manip.getStringReturnIntOrFloat(stack.pop())
    name = stack.pop()
    typ = stack.pop()
    nameExists = False
    invalideName = False
    for i in variables:
        if i[0] == name: nameExists = True; break
    if name in keywords: invalideName = True
    if type(manip.getStringReturnIntOrFloat(name)) != str: invalideName = True
    if nameExists: error(line, 'the variable "' + name + '" already exists')
    else:
        if invalideName: error(line, 'the variable name "' + name + '" is unacceptable')
        else: 
            if typ == 'public': variables.append([1, name, value])
            else: variables.append([inFunc.pop(), name, value])
    return variables
def printing(line: int, stack: list, variables: list, inFunc: list):
    stack.pop()
    value = list(stack.pop())
    toPrint = ''
    varName = ''
    checkingVar = False
    count = 0
    while count < len(value):
        i = value[count]
        if checkingVar:
            varName += i
            for j in variables:
                if j[0] == 1 or j[0] == inFunc[-1]:
                    if j[1] == varName: toPrint += str(j[2]); varName = ''; checkingVar = False; break
        else:
            if i == '&': checkingVar = True
            elif i == '\\':
                if count != len(value) - 1:
                    if value[count + 1] == '&': toPrint += '&'; value.pop(count + 1)
                    elif value[count + 1] == 'n': toPrint += '\n'; value.pop(count + 1)
                else: toPrint += '\\'
            else: toPrint += i
        count += 1
    print(toPrint, end='')
def varChangeVal(line: int, stack: list, variables: list, inFunc: list):
    value = 0
    stack.pop()
    if stack[1] == '++' or stack[1] == '--': op = stack.pop(); name = stack.pop()
    else: value = stack.pop(); op = stack.pop(); name = stack.pop()
    nameExists = False
    for i in variables:
        if i[0] == 1 or i[0] == inFunc[-1]:
            if i[1] == name: nameExists = True; break
    if op not in varOps: error(line, '"' + op + '" is not a valid variable operator')
    if nameExists:
        for i in variables:
            if i[1] == name:
                value = manip.getStringReturnIntOrFloat(value)
                if op == '=': i[2] = value
                if op == '+=': i[2] += value
                if manip.getStringReturnIntOrFloat(value) != str:
                    if op == '-=': i[2] -= value
                    if op == '*=': i[2] *= value
                    if op == '/=': i[2] /= value
                    if op == '++': i[2] += 1
                    if op == '--': i[2] -= 1
                else:
                    if op != '=' or op != '+=': error(line, "the variable operator '" + op + '" cannot be done on strings')
    else: error(line, 'the variable "' + name + '" does not exist')
    return variables