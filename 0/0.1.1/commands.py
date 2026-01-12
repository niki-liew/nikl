import manip

numbers = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0']
mathOperators = ['+', '-', '*', '/', '==', '!', '>', '<', '>=', '<=']
vcvOperators = ['=', '+=', '-=', '*=', '/=', '++', '--']

def error(line: int, msg: str):
    print('error on line ' + str(line) + ', ' + msg)

def protection(line: int, minReqLen: int, stackLen: int): # work on this
    if stackLen <= minReqLen: error(line, 'insufficient operands'); return 0

def getType(value: object):
    value = str(value)
    if value.isnumeric() or value[0] == '-' and value[1:].isnumeric(): return 'integer'
    elif manip.inListNumberOf('.', list(value)) == 1 and manip.listToStr(manip.inListRemove('.', list(value))).isnumeric(): return 'float'
    else: return 'string'

def math(line: int, stack: list, variables: list):
    operator = stack[len(stack) - 1]
    value2 = stack[len(stack) - 2]
    value1 = stack[len(stack) - 3]

    validOperator = operator in mathOperators
    validValues = True

    for i in variables:
        if i[0] == value1: value1 = i[1]
        if i[0] == value2: value2 = i[2]

    if getType(value1) == 'integer' or getType(value1) == 'float':
        if getType(value1) == 'integer': value1 = int(value1)
        else: value1 = float(value1)
    else: validValues = False

    if getType(value2) == 'integer' or getType(value2) == 'float':
        if getType(value2) == 'integer': value2 = int(value2)
        else: value2 = float(value2)
    else: validValues = False

    if validOperator and validValues:
        if operator == '+': return value1 + value2
        if operator == '-': return value1 - value2
        if operator == '*': return value1 * value2
        if operator == '/': return value1 / value2
        if operator == '==': 
            if value1 == value2: return 1
            else: return 0
        if operator == '!': 
            if value1 != value2: return 1
            else: return 0
        if operator == '<': 
            if value1 < value2: return 1
            else: return 0
        if operator == '>': 
            if value1 > value2: return 1
            else: return 0
        if operator == '<=': 
            if value1 <= value2: return 1
            else: return 0
        if operator == '>=': 
            if value1 >= value2: return 1
            else: return 0
    else:
        if validOperator == False: error(line, '"' + operator + '" is not a valid operator')
        if validValues == False: error(line, 'math can only be done on numbers')

def let(line: int, stack: list, variables: list):
    value = stack[len(stack) - 1]
    name = stack[len(stack) - 2]

    nameAlreadyExists = False
    invalidName = True

    if getType(name) == 'string': invalidName = False
    if manip.getThingInStringInList(name, mathOperators) == 1: invalidName = True
    if manip.getThingInStringInList(name, vcvOperators) == 1: invalidName = True
    if name.isnumeric(): invalidName = True

    for i in variables:
        if i[0] == name: nameAlreadyExists = True; break

    if nameAlreadyExists == False and invalidName == False: return [name, value]
    else: 
        if nameAlreadyExists: error(line, 'the variable ' + name + ' already exists')
        elif invalidName: error(line, 'the name ' + name + ' is unacceptable')

def variableChangeValue(line: int, stack: list, variables: list):
    value = stack[len(stack) - 1]
    operation = stack[len(stack) - 2]
    name = stack[len(stack) - 3]

    nameExists = True
    validOp = True

    if manip.getThingInStringInList2DLiteral(name, variables, 0) == 0: nameExists = False
    if operation in vcvOperators == False: validOp = False

    if nameExists and validOp: 
        for i in variables:
            if i[0] == name:
                if operation == '=': i[1] = value; break
                else:
                    if getType(i[1]) == 'string' and getType(value) != 'string' or getType(i[1]) != 'string' and getType(value) == 'string': error(line, "type mismatch"); break
                    else:
                        if getType(i[1]) == 'string' and getType(value) == 'string':
                            if operation == '+=': i[1] += value; break
                        elif getType(i[1]) != 'string' or getType(value) != 'string':
                            if getType(i[1]) == 'float': i[1] = float(i[1])
                            if getType(i[1]) == 'integer': i[1] = int(i[1])
                            if getType(value) == 'float': value = float(value)
                            if getType(value) == 'integer': value = int(value)
                            if operation == '+=': i[1] += value; break
                        if getType(i[1]) == 'string' or getType(value) == 'string': error(line, 'cannot do such operations on strings'); break
                        else:
                            if getType(i[1]) == 'float': i[1] = float(i[1])
                            if getType(i[1]) == 'integer': i[1] = int(i[1])
                            if getType(value) == 'float': value = float(value)
                            if getType(value) == 'integer': value = int(value)
                            if operation == '-=': i[1] -= value; break
                            if operation == '*=': i[1] *= value; break
                            if operation == '/=': i[1] /= value; break
                            if operation == '++': i[1] += 1; break
                            if operation == '--': i[1] -= 1; break
    else:
        if nameExists == False: error(line, "variable name " + name + " does not exist")
        if validOp == False: error(line, "the operation " + operation + " is unacceptable")

    return variables