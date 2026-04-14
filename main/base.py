from DBConnect import DBComector

def Q_SMfactor(query=dict()):
    sql = "select * from SMfactor where status = 'Y' "
    #print(query)
    for key,value in query.items():
        sql += "and " + key + " = '" + value + "' "
    dict_q = DBComector.executeQuery('KV',sql)
    return dict_q

def lotship_s8(lotship):
    Y = ["YC","YT","KY"]
    B = ["BC","BT","KY"]
    C = ["CC","CT","KC"]
    H = ["DT"]
    D = ["TF"]
    en = lotship[6:]
    if len(en) == 4 and lotship[6]=="F" :
        return "F"
    if len(en) == 1:
        return en
    if Y.count(en[:2]):
        return "Y"
    if B.count(en[:2]):
        return "B"
    if C.count(en[:2]):
        return "C"
    if H.count(en[:2]):
        return "DT"
    if D.count(en[:2]):
        return "TF"
    return "1Z"

def lotship(lotship):
    def change_ascii(data):
        i = int(data)
        if i < 10:
            return str(i)
        i = chr(i+55)
        return str(i)
    Y = lotship[:2]
    M = change_ascii(lotship[2:4])
    D = change_ascii(lotship[4:6])
    return Y+M+D


if __name__ == '__main__' :
    print(Q_SMfactor())