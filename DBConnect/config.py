from DBConnect import base
def DBName(link):
    linkname ={
        'KV': ['sql','DRIVER={ODBC Driver 17 for SQL Server};SERVER=(local);DATABASE=boolean;UID=sa;PWD=!QAZ2wsx'],
        'BOOL': ['sql','DRIVER={ODBC Driver 17 for SQL Server};SERVER=192.168.66.133;DATABASE=boolean;UID=sa;PWD=!QAZ2wsx'],
        'KV-172': ['sql', 'DRIVER={ODBC Driver 17 for SQL Server};SERVER=192.168.66.172;DATABASE=KV_TEST;UID=sa;PWD=!QAZ2wsx'],
        'KVFS': ['sql', 'DRIVER={SQL Server Native Client 11.0};SERVER=192.168.37.4;DATABASE=KV;UID=sa;PWD=Admin!234'],
        'tiptop-kv':['oracle','kv/kv@KFIPROD'],
        'BPM':['sql','DRIVER={SQL Server Native Client 11.0};SERVER=192.168.66.210;DATABASE=BPMDB_new;UID=sa;PWD=!QAZ2wsx'],
        'WS': ['sql', 'DRIVER={SQL Server Native Client 11.0};SERVER=192.168.66.198;DATABASE=WS;UID=ws;PWD=!QAZ2wsx'],
        'BPM-KFI': ['sql','DRIVER={SQL Server Native Client 11.0};SERVER=192.168.66.210;DATABASE=BPMFD-KFI;UID=sa;PWD=!QAZ2wsx'],
        'KV-198': ['sql', 'DRIVER={SQL Server Native Client 11.0};SERVER=192.168.66.133;DATABASE=erp;UID=sa;PWD=!QAZ2wsx'],
        'KV125': ['sql','DRIVER={ODBC Driver 17 for SQL Server};SERVER=192.168.66.125;DATABASE=KV;UID=wt;PWD=!QAZ2wsx'],
    }
    if link in linkname.keys():
        return linkname[link]
    else:
        return None

if __name__ == '__main__':
    print(DBName('KV-172'))
    
    