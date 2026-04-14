from model import base
import pyodbc
from DBConnect import DBComector
import json, threading, time, datetime
import logging
import socket

programName = 'P0015'
log_filename = 'P0015-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\Test\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')


def getBarcode(sdate,beh):
    sql =f"""
        select b.NBARCODE,b.BARCODE,a.PR_NO,a.PR_NAME,a.DEREMARK,a.PR_SIZE,a.PR_WEIGHT ,a.AT_LINK from SMbarcode01 a with (nolock)
        left join SMbarcode01 b with (nolock) on a.BARCODE=b.NBARCODE 
        where a.pr_size = '1H'
        and (a.AT_LINK like '%S015%')
        and b.NBARCODE is not null
        and a.GETDATE >='{sdate} 05:00:00' 
        and a.GETDATE <='{sdate} 23:59:00'
        and a.beh_no in ({beh})
        order by a.pr_no,a.DEREMARK
    """
    logging.info(sql)
    return DBComector.executeQuery('KV', sql)
    
def getShip(sdate,beh):
    sql =f"""  SELECT  OGB01,OCC02 ,GEN02,OGB04,OGB06,OGB092,ogbud08,OGB910 FROM KV.Ogb_file b
        LEFT JOIN KV.oga_file a ON oga01=OGB01
        LEFT JOIN KV.occ_file c ON occ01=oga04
        LEFT JOIN KV.gen_file d ON gen01=ogaud03
        WHERE 
        oga41= '{beh}' 
        AND oga69 =TO_date('{sdate}','yyyy-mm-dd') 
        and substr(Ogb04,1,1) <> 'M'
        AND ogaconf <>'X' 
        AND ogb17 ='N' 
        and ogbud08 is not null
         and (oga04 ='F20270' or ogaud03='G10011')
        union all
        SELECT  OGB01,OCC02 ,GEN02,OGB04,OGB06,OGG092,ta_ogg01,OGG10 FROM KV.Ogb_file 
        LEFT JOIN KV.oga_file ON oga01=OGB01
        LEFT JOIN kv.ogg_file ON ogg01=OGB01 AND ogg03=ogb03 AND ogg20='1' AND ta_ogg01>0 
				LEFT JOIN KV.occ_file c ON occ01=oga04
				LEFT JOIN KV.gen_file d ON gen01=ogaud03
        WHERE 
        oga41= '{beh}' 
        AND oga69 =TO_date('{sdate}','yyyy-mm-dd') 
        AND ogaconf <>'X' 
        AND ogg20='1' 
        AND ta_ogg01>0 
		and (oga04 ='F20270' or ogaud03='G10011') """

    return DBComector.executeQuery('tiptop-kv', sql)  
    
def getclient(sdate,wkno):
    apfinpd=""
    
    ip_list =['192.168.31.112','192.168.31.114','192.168.31.116','192.168.31.117','192.168.31.120','192.168.31.121','192.168.31.123','192.168.31.124','192.168.57.103']
    results =list()
    if len(wkno)>0:
        apfinpd = f""" and workorder='{wkno}' """
    
    sql = f"""
        select Sdate=convert(varchar(10),sdate,121), WorkOrder, empid,gen02,STime1=FORMAT(STime1, 'hh\:mm'),ETime1=FORMAT(ETime1, 'hh\:mm') from wt.dbo.woemps a
        left join wt.dbo.GEN_FILE b on a.Empid=gen01
        where SDate ='{sdate}'
        and (Etime1='00:00' or Etime1 is null)
          
            {apfinpd}
            order by empid,STime1
        """
    for item in ip_list:
        wklist = execSQL(item, sql)
        if wklist :
            results.extend(wklist)
    
    return results
    
def execSQL(ip,sql):
    logging.info(sql)
    link = 'DRIVER={SQL Server Native Client 11.0};SERVER='+ip+';DATABASE=WT;UID=sa;PWD=!QAZ2wsx'
    
    
    if(TestConn(ip,1433)==True):
        
        try:
            conn = pyodbc.connect(link)
            #conn = pyodbc.connect("DRIVER={SQL Server Native Client 11.0};SERVER=192.168.31.120;DATABASE=WT;UID=sa;PWD=!QAZ2wsx")
            cursor = conn.cursor().execute(sql)
            results = [dict(zip([column[0] for column in cursor.description], row)) for row in cursor.fetchall()]
            conn.close()
            return results
        except (pyodbc.Error,pyodbc.OperationalError) as ex:
            return ex
    else:
        return [] 

def TestConn(host, port):
    logging.info('----------TestConn----------')
    try:
        # 创建 socket 连接
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        # 设置连接超时时间为1秒
        s.settimeout(1)
        # 尝试连接端口
        s.connect((host, port))
        # 连接成功
        logging.info(f"Port {port} on {host} is open")
        # 关闭连接
        s.close()
        return True
    except socket.error:
        # 连接失败
        logging.info(f"Port {port} on {host} is closed")
        return False
