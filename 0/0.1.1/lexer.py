import manip

def lex(raw: list):
    result = []
    word = ''
    inString = False
    for j in raw:
        for i in j:
            if inString:
                if i == '"': word += i; result.append(word); word = ''; inString = False
                else: word += i
            else: 
                if i == ' ': result.append(word); word = ''
                elif i == ';': result.append(word); result.append(';'); word = ''
                elif i == '\n': result.append(word); result.append('\n'); word = ''
                else: word += i
            if i == '"': result.append(word); word += i; inString = True
    result.append(word)
    result = manip.inListRemove('"', result)
    result = manip.inListRemove('', result)
    return result
