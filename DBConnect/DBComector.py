from DBConnect import base
import pyodbc,os
import pandas as pd
import cx_Oracle
from DBConnect.config import DBName
import logging
from datetime import datetime

os.environ['NLS_LANG'] = 'SIMPLIFIED CHINESE_CHINA.UTF8' #修改查詢後的編碼為UTF8

programName = 'python'
log_filename = 'python-'+ datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\2026\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')

def executeQuery(DB,sql,add=list()):
    logging.info('----------------executeQuery------------------')
    link = DBName(DB)
    logging.info(link)
    logging.info(sql)
    if link[0] == 'sql':
        try:
            conn = pyodbc.connect(link[1])
            cursor = conn.cursor().execute(sql, add)
            results = [dict(zip([column[0] for column in cursor.description], row)) for row in cursor.fetchall()]
            conn.close()
            return results
        except (pyodbc.Error,pyodbc.OperationalError) as ex:
            
            logging.info(ex)
            return ex
    elif link[0] =='oracle':
        try:
            conn = cx_Oracle.connect(link[1])
            cursor = conn.cursor().execute(sql,add)
            results = [dict(zip([d[0] for d in cursor.description],row)) for row in cursor.fetchall()]
            conn.close()
            return results
        except(cx_Oracle.Error,cx_Oracle.OperationalError) as ex:
            return ex
    else:
        return None
        
def executeDF(DB,sql):
    link = DBName(DB)
    conn = pyodbc.connect(link[1])
    try:
        df = pd.read_sql(sql, conn)
    finally:
        conn.close()
    return df
        

def executeSQL(DB,sql,add=list()):
    link = DBName(DB)
    if link[0] == 'sql':
        try:
            logging.info(sql)
            conn = pyodbc.connect(link[1])
            conn.cursor().execute(sql, add)
            conn.commit()
            conn.close()
            return True
        except (pyodbc.Error, pyodbc.OperationalError) as ex:
            logging.info(ex)
            return ex
    elif link[0] == 'oracle':
        try:
            conn = cx_Oracle.connect(link[1])
            conn.cursor().execute(sql, add)
            conn.commit()
            conn.close()
            return True
        except (cx_Oracle.Error, cx_Oracle.OperationalError) as ex:
            return ex
    else:
        return None
def execSP(DB,sql,add=list()):
    link = DBName(DB)
    if link[0] == 'sql':
        with pyodbc.connect(link[1]) as conn:
            with conn.cursor() as cursor:
                cursor.execute(sql,add)
                ct = 0
                while True:
                    columns = cursor.description
                    if cursor.description:
                        results = [dict(zip([column[0] for column in cursor.description], row)) for row in cursor.fetchall()]
                        #logging.info(results)
                    if not cursor.nextset():
                        break
                    ct += 1
        return results
    else:
        with cx_Oracle.connect(link[1]) as conn:
            with conn.cursor() as cursor:
                # 调用存储过程 (Oracle 不能用 EXEC，要用 callproc 或 BEGIN...END)
                cursor.execute("BEGIN asyseqnoget_sp(:1, :2); END;", ['CPNO', ''])

                ct = 0
                while True:
                    logging.info(ct)
                    if cursor.description:
                        results = [dict(zip([column[0] for column in cursor.description], row)) for row in
                                   cursor.fetchall()]
                        logging.info(results)
                    if not cursor.nextset():  # Oracle 可能不支持 nextset()，可以去掉
                        break
                    ct += 1

                conn.commit()  # Oracle 需要手动提交事务

def executeQuery2(DB,sql,add=list()):
    link = DBName(DB)
    if link[0] == 'sql':
        try:
            conn = pyodbc.connect(link[1])
            cursor = conn.cursor().execute(sql, add)
            results = cursor.fetchall()
            columns = cursor.description
            #results = [dict(zip([column[0] for column in cursor.description], row)) for row in cursor.fetchall()]
            conn.close()
            return results,columns
        except (pyodbc.Error,pyodbc.OperationalError) as ex:
            return ex,None
    elif link[0] =='oracle':
        try:
            conn = cx_Oracle.connect(link[1])
            cursor = conn.cursor().execute(sql, add)
            columns = cursor.description
            results = cursor.fetchall()
            #results = [dict(zip([d[0] for d in cursor.description],row)) for row in cursor.fetchall()]
            conn.close()
            return results,columns
        except(cx_Oracle.Error,cx_Oracle.OperationalError) as ex:
            return ex,None
    else:
        return None,None

def executeSQL2(DB,sql,add=list()):
    link = DBName(DB)
    if link[0] == 'sql':
        try:
            conn = pyodbc.connect(link[1])
            cursor = conn.cursor()
            cursor.fast_executemany = True
            cursor.executemany(sql, add)
            conn.commit()
            conn.close()
            return True
        except (pyodbc.Error, pyodbc.OperationalError) as ex:
            logging.info(ex)    
            return ex
    elif link[0] == 'oracle':
        try:
            conn = cx_Oracle.connect(link[1])
            cursor = conn.cursor()
            cursor.executemany(sql, add)
            conn.commit()
            conn.close()
            return True
        except (cx_Oracle.Error, cx_Oracle.OperationalError) as ex:
            return ex
    else:
        return None
        
def executeList(DB,sql,data_list=list()):
    
    link = DBName(DB)
    if link[0] == 'sql':
        try:
            conn = pyodbc.connect(link[1])
            cursor = conn.cursor()
            #for strsql in data_list:
            #    cursor.execute(strsql)
            cursor.executemany(sql,data_list)
            # 提交更改
            conn.commit()
            cursor.close()
            # 關閉連接
            conn.close()
            return 'OK'
        except (pyodbc.Error,pyodbc.OperationalError) as ex:
            logging.info(ex)
            return ex
    elif link[0] =='oracle':
        try:
            conn = cx_Oracle.connect(link[1])
            cursor = conn.cursor()
            for strsql in data_list:
                cursor.execute(strsql)
            
            conn.commit()
            cursor.close()
            conn.close()
            #return results
        except(cx_Oracle.Error,cx_Oracle.OperationalError) as ex:
            return ex
    else:
        return None

def execSQL(DB,sql,add=list()):
    link = DBName(DB)
    if link[0] == 'sql':
        try:
            conn = pyodbc.connect(link[1])
            conn.cursor().execute(sql)
            conn.commit()
            conn.close()
            return True
        except (pyodbc.Error, pyodbc.OperationalError) as ex:
            return ex
    elif link[0] == 'oracle':
        try:
            conn = cx_Oracle.connect(link[1])
            conn.cursor().execute(sql, add)
            conn.commit()
            conn.close()
            return True
        except (cx_Oracle.Error, cx_Oracle.OperationalError) as ex:
            return ex
    else:
        return None
        
def batchSQL(DB, sqllist):
    link = DBName(DB)
    if link[0] == 'sql':
        conn = pyodbc.connect(link[1])
        cursor = conn.cursor()
        try:
            # 逐筆執行 SQL
            for sql in sqllist:
                cursor.execute(sql)
            # 提交事務
            conn.commit()
            print("批次執行成功！")
        except Exception as e:
            # 如果發生錯誤，回滾事務
            conn.rollback()
            logging.info(f"執行失敗，錯誤信息: {e}")
        finally:
            # 關閉游標
            cursor.close()
    elif link[0] == 'oracle':
        conn = cx_Oracle.connect(link[1])
        try:
            cursor = conn.cursor()
            for sql in sqllist:
                cursor.execute(sql)
            conn.commit()
        except Exception as e:
            # 如果發生錯誤，回滾事務
            conn.rollback()
            logging.info(f"執行失敗，錯誤信息: {e}")
        finally:
            # 關閉游標
            cursor.close()

def execMany(DB,sql,add=None):
    link = DBName(DB)
    if add== None:
        add =[]
    
    if link[0] == 'sql':
        try:
            conn = pyodbc.connect(link[1])
            cursor = conn.cursor()
            cursor.fast_executemany = True
            cursor.executemany(sql, add)
            conn.commit()
            conn.close()
            return True
        except (pyodbc.Error, pyodbc.OperationalError) as ex:
            return ex
    elif link[0] == 'oracle':
        
        conn = cx_Oracle.connect(link[1])
        try:
            cursor = conn.cursor()
            cursor.executemany(sql, add)
            conn.commit()
            conn.close()
            return True
        except cx_Oracle.DatabaseError as e:
            conn.rollback()
        except (cx_Oracle.Error, cx_Oracle.OperationalError) as ex:

            return ex
    else:
        return None
        
def exeList(DB,data_list=list()):
    
    link = DBName(DB)
    logging.info(link)
    if link[0] == 'sql':
        try:
            conn = pyodbc.connect(link[1])
            cursor = conn.cursor()
            conn.execute('BEGIN TRANSACTION')
            for strsql in data_list:
                cursor.execute(strsql)
            
            # 提交更改
            conn.commit()
            cursor.close()
            # 關閉連接
            conn.close()
            return 'OK'
        except (pyodbc.Error,pyodbc.OperationalError) as ex:
            logging.info(ex)
            return ex
    elif link[0] =='oracle':
        try:
            conn = cx_Oracle.connect(link[1])
            cursor = conn.cursor()
            conn.execute('BEGIN TRANSACTION')
            for strsql in data_list:
                cursor.execute(strsql)
            
            conn.commit()
            cursor.close()
            conn.close()
            #return results
        except(cx_Oracle.Error,cx_Oracle.OperationalError) as ex:
            return ex
    else:
        return None

if __name__ == '__main__':
    sql = "select * from ITFILE_D where NDATE = '2020/04/20'"
    print(executeQuery('KV',sql))
