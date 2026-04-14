from model import base
import logging, datetime
log_filename = 'APIScan-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\Test\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
                        
class Common():
    def __init__(self):
        self.Account = str()
        self.TT_prno = str()
    
    def encode(skey):
        array = []  # 初始化空列表
        for c in skey:
            if ' ' < c <= 'd':  # 條件 1：字符在 ' ' 到 'd' 之間
                array.append(chr(ord(c) + 0x16))  # 加上 0x16
            elif 'd' < c <= 'z':  # 條件 2：字符在 'd' 到 'z' 之間
                array.append(chr((ord(c) - ord('d')) + 0x20))  # 計算偏移量
            else:
                array.append(c)  # 其他字符保持不變
        return "".join(array)  # 將列表轉為字符串
    
    def decode01(t_strT: str) -> str:
        array = list(t_strT)
        for i in range(len(array)):
            c = array[i]
            if '6' < c <= 'z':
                array[i] = chr(ord(c) - 0x16)
            elif ' ' < c <= '6':
                array[i] = chr((ord(c) + ord('d')) - 0x20)
        return "".join(array)
        
      
    def decode(skey):
        array = []  # 初始化空列表
        for c in skey:
            if '6' < c <= 'z':  # 條件 1：字符在 ' ' 到 'd' 之間
                array.append(chr(ord(c) - 0x16))  # 加上 0x16
            elif ' ' < c <= '6':  # 條件 2：字符在 'd' 到 'z' 之間
                array.append(chr((ord(c) + ord('d')) - 0x20))  # 計算偏移量
            else:
                array.append(c)  # 其他字符保持不變
        return "".join(array)  # 將列表轉為字符串    
    
    @staticmethod
    def getmenu(grouped_data):
        menustr = ""
        for (moduno, modudesc), funcs in grouped_data.items():
            menustr += f"""
            <li class='nav-item active dropdown'>
                <a class='nav-link dropdown-toggle' href='#' id='{moduno}Management' role='button' data-toggle='dropdown' aria-haspopup='true' aria-expanded='false'>
                   {modudesc}
                </a>
                <div class='dropdown-menu' aria-labelledby='{moduno}Management'>
                    {Common.getfunc(funcs, moduno)}
                </div>
            </li>
            """
        return menustr
        
    @staticmethod
    def getfunc(fdata, moduno):
        funcstr = ""
        logging.info('------------------getfunc--------------')
        logging.info(fdata)
        logging.info(moduno)
        for item in fdata:
            # 確保每個項目包含 'funcno' 和 'funcdesc' 鍵
            funcno = item.get('funcno', 'N/A')
            funcdesc = item.get('funcdesc', 'No description')
            funcstr += f"""<a class='dropdown-item' href='/{moduno}/{funcno}/'>{funcno}-{funcdesc}</a> """
        return funcstr
        

    def SetSQLstring(updcolumns, datas,joinstring):
        sqlstr = joinstring.join(
            [
                f"{col} = '{datas[col]}'" if isinstance(datas[col], str)
                else f"{col} = {datas[col]}"
                for col in updcolumns if col in datas
            ]
        )
        return sqlstr
    
    def SetSQLstr(notincols, datas):
        sql_parts = [
        f"{col} = '{datas[col]}'" if isinstance(datas[col], str) 
        else f"{col} = {datas[col]}"
        for col in datas if col not in notincols
        ]
        
        # 使用 joinstring (例如 ", ") 將各個片段串接起來
        sqlstr = (",").join(sql_parts)
        return sqlstr
        
    def SetSQLwhere(updcolumns, datas):
        sqlstr = " and ".join(
            [
                f"{col} = '{datas[col]}'" if isinstance(datas[col], str)
                else f"{col} = {datas[col]}"
                for col in updcolumns if col in datas
            ]
        )
        return sqlstr