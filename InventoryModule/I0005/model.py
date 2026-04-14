from model import base
from DBConnect import DBComector

import json,threading,time,datetime
import logging

log_filename = 'APIScan-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\python\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')


def Pickgo(en,date):
    parm = {'P1': en, 'P2': date}
    sql = """
        SELECT Oga01,to_char(Oga02,'yyyy-mm-dd') OGA02,Oga04,occ02,OGAUD02 
        FROM (
        select oga01,Oga02,Oga04,occ02,case 
        when ogaud02 = 'T' then '已確認T'
        when ogaud02 = 'Y' then '已印表Y'
        when ogaud02 = 'C' then '已出庫C'
        else '未確認N'
        end OGAUD02 
        from KV.oga_file 
        left join KV.occ_file on oga04 = occ01
        where oga69 =TO_date(:P2,'yyyy-mm-dd') 
        and oga69 > sysdate-6 
        and oga41 = :P1 
        and (ogaconf <>'X' or (ogaconf ='Y' and OGA01 LIKE '__503%')) 
        Union All 
        select imm01,imm02,ta_imm002,occ02,case 
        when TA_IMM009 = 'T' then '已確認T'
        when TA_IMM009 = 'Y' then '已印表Y'
        when TA_IMM009 = 'C' then '已出庫C'
        else '未確認N'
        end OGAUD02 
        from KV.imm_file
        left join KV.occ_file on ta_imm002 = occ01 
        where immud13=TO_date(:P2,'yyyy-mm-dd') 
        and immud13 > sysdate-6 
        and ta_imm001 = :P1 
        and immconf <>'X' 
        and SUBSTR(imm01,2,4) in ('M040','M041','M045') 
        ) oga1 order by Oga01,Oga04
    """
    return DBComector.executeQuery('tiptop-kv', sql, parm)

def KV_Pickgo(en):
    parm = [en]
    sql = """
        select DISTINCT IM_SANO1,UP_DATE 
        from ITFILE_D
        where
        STATUS = 'E'
        AND IS_DEL = '0'
        and CR_DATE > GETDATE()-8
        and beh_no = ?
    """
    return DBComector.executeQuery2('KV', sql, parm)

def KV_sagood_De(form):
    parm = [form]
    sql = """
        delete from SAGOOD where SAGOOD_no=?
    """

    DBComector.executeSQL('KV', sql, parm)

def KV_sagooddetail_De(form):
    parm = [form]
    sql = """
        delete from SAGOODdetail where SAGOOD_no=?
    """
    DBComector.executeSQL('KV', sql, parm)

def UpdateIM_SANO1_Null(en,form):
    parm = [en,form]
    sql = """
        update SMbarcode01 set IM_SANO1 =null,IM_SAdate=null
        FROM SMbarcode01 
        where beh_no = ?
        AND IM_SANO1 = ? 
    """

    DBComector.executeSQL('KV', sql, parm)

def KR_itfile_d_Up(form):
    parm = [form]
    sql = """
        update ITFILE_D set STATUS ='N',up_date=getdate()
        where
        IM_SANO1 =?
        and STATUS='E'
        and IS_DEL = '0'
    """

    DBComector.executeSQL('KV', sql, parm)

def KV_oga_file_Up(form):
    parm = {'P1': form}
    sql = """
        update KV.oga_file set ogaud02 = 'Y' 
        where oga01 = :P1
    """

    DBComector.executeSQL('tiptop-kv', sql, parm)

def KV_imm_file_Up(form):
    parm = {'P1': form}
    sql = """
        update KV.imm_file set ta_imm009 = 'Y' 
        where imm01 = :P1
    """

    DBComector.executeSQL('tiptop-kv', sql, parm)

def KV_imsatemp_De(form):
    sql = f"""
        delete from imsatemp where saout_no='{form}'
    """

    DBComector.executeSQL('KV', sql)

def KV_imsatemp1_De(form):
    sql = f"""
        delete from imsatemp1 where saout_no='{form}'
    """

    DBComector.executeSQL('KV', sql)