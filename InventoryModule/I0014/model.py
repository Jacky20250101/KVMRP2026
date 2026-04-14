from model import base
from DBConnect import DBComector
import logging
                        
def getImnfile(sdate):
    sql = f"""
        select imn01,ta_imm002,occ02,TO_char(imm02,'yyyy-mm-dd') as imm02,imn03,ima02,imn06,imn10,imn17,imn28,imnud10,imnud05,imnud06,imm09
        from kv.imn_file 
        left join kv.imm_file b on imn01=imm01
        left join kv.occ_file c on occ01=ta_imm002
        left join kv.ima_file c on imn03=ima01
        where imn03 like '2%'
        and imn03 not like '%H'
        and imn01 like 'Y%'
        and ta_imm002<>'C10119'
        and (imn06 like '%CN' or imn06 like '%CT') 
        and TO_char(IMMUD13,'yyyy-mm-dd')='{sdate}'
    """
    logging.info(sql)
    return DBComector.executeQuery('tiptop-kv', sql)    

