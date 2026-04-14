from django.shortcuts import render,redirect
from django.contrib import messages
from django.contrib.auth import authenticate
from django.contrib.auth import login as auth_login
from django.contrib.auth import logout as aut_logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

from django.http import HttpResponse
from account import ldap
from account.models import User
from account import model
from model.Common import Common
import time, datetime

import logging

import socket
import logging
from django.urls import reverse
from urllib.parse import urlencode

log_filename = 'APIScan-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\Test\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')
# Create your views here.

def upGroup(username,memberOf):
    pass
    #print(username,memberOf)

def localUserupdate(username,password,data=dict()):
    #AD帳號檢查
    if ('status' in data) and (data['status'] if 'status' in data else False == True):
        try:
            #帳號更新
            user = User.objects.get(username=username)
            user.set_password(data['password'])
            user.first_name = data['givenName']
            user.last_name = data['sn']
            user.fullName = data['cn']
            user.save()
            upGroup(username, data['memberOf'])
        except Exception as e :
            #新增帳號
            user = authenticate(username=username,password=password)
            if not user:
                User.objects.create_user(
                        username= data['sAMAccountName'],
                        password= data['password'],
                        fullName= data['cn'],
                        last_name = data['sn'],
                        first_name = data['givenName'],
                    )
                upGroup(username, data['memberOf'])


def login(request):
    template = 'account/login.html'
    logging.info('-----------------------------account login----------------------------------')
    if request.method == 'GET':
        return render(request,template,{'nextURL':request.GET.get('next')})
    
    comp = request.POST.get('comp')
    username = request.POST.get('username')
    password = request.POST.get('password')
    logging.info('account login ------------')
    logging.info(comp)
    #user.set_password('1234')
    #user.save() 
    
    
    response = HttpResponse('Cookie')
    #response.set_cookie('loginname',username)
    #hostname = socket.gethostname()
    
    IPAddr = request.META['REMOTE_ADDR']
    #

    #logging.info('user:'+ username + ' ip:'+IPAddr)
    
    if not username or not password:
        messages.error(request,'請填寫帳號密碼')
        return render(request,template)
    encoded_p="G"
    #commons = Common()
    #common_instance = Common()
      
    #denum = Common.encode("1234qwer")
    #logging.info(denum)
    data = model.USER_Login(username,password,comp)
    logging.info(data)
    if data:
        chkpwd = Common.encode(password)
        if data[0].get('password')== chkpwd:
            user = authenticate(username=username,password=password)
            logging.info('-----------------------------permissions---------------------------------')
            logging.info(user)
            if not user :
                # 如果用戶不存在 sqllite django_kv，則創建一個新用戶
                User.objects.create_user(
                        username= username,
                        password= password,
                        fullName= f""" {data[0]['compname']}_{data[0]['fname']} """,
                        last_name = "",
                        first_name = "",
                    )
                
                # 登錄用戶
                user = authenticate(username=username,password=password)
            else:
                new_full_name = f"{data[0]['compname']}_{data[0]['fname']}"
                if user.fullName != new_full_name:
                    user.fullName = new_full_name
                    user.save()
            user_permissions = []
                # 假設這裡用戶的權限存儲在 dbo.asyuserrgt 表中
            permissions = model.get_user_permissions(username)
            logging.info(permissions)
            # 3. 根據查詢結果設置權限
            for permission in permissions:
                if permission.get('funcno'):
                    user_permissions.append({
                        'modudesc': permission.get('modudesc'),
                        'funcno': permission.get('funcno'),
                        'funcdesc': permission.get('funcdesc'),
                        'moduno': permission.get('moduno'),
                        'sortno': permission.get('sortno')
                    })

            # 4. 將權限保存在 session 中
            request.session['user_permissions'] = user_permissions        #auth_login(request, user_obj)
            request.session['userid'] = username
            request.session['comp'] = comp
        else:
            messages.error(request,'密碼錯1')
            return render(request,template)
    else:
        messages.error(request,'無此帳號：'+username)
        return render(request,template)
    #auth_login(request,user)
    
    #AD 串接檢查
    #AD = ldap.login(username,password)
    #更新local user資料
    #if AD['status'] == True:
    #    localUserupdate(username,password,AD)

    #local user登入檢查
    #user = authenticate(username=username, password=password)
    #if not user:
    #    messages.error(request,'登入失敗')
    #    return render(request,template)
    auth_login(request,user)

    nextURL = request.POST.get('nextURL')

    if nextURL:
        return redirect(nextURL)
    
    request.session['user'] = username
    request.session['comp'] = comp

    messages.success(request,'登入成功')
    return redirect('main:main')
    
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
        
def loginAuto(request):
    template = 'account/login.html'
    #username = 'jaylee'
    #password = 'X@KingXXXX'
    username='fslivestock'
    password='!aKF83600472'
    response = HttpResponse('Cookie')
    
    IPAddr = request.META['REMOTE_ADDR']
    #

    #logging.info('user:'+ username + ' ip:'+IPAddr)
    
    if not username or not password:
        messages.error(request,'請填寫帳號密碼')
        return render(request,template)

    #AD 串接檢查
    AD = ldap.login(username,password)
    #更新local user資料
    if AD['status'] == True:
        localUserupdate(username,password,AD)

    #local user登入檢查
    #user = authenticate(username=username, password=password)
    #if not user:
    #    messages.error(request,'登入失敗')
    #    return render(request,template)
    #auth_login(request,user)

    nextURL = request.POST.get('nextURL')
    if nextURL:
        return redirect(nextURL)
    
    request.session['user'] = 'jaylee'
    my_car = request.session['user']
    
    #logging.info('/Mis/M0001/main.html')
    messages.success(request,'登入成功')
    return redirect('/Mis/M0001/')

@login_required
def logout(request):
    #logging.info('--------logout----------')
    uid = request.user
    aut_logout(request)
    request.session['user_permissions']=[]
    messages.success(request,'登出成功')
    query_params = urlencode({'logotype': 'logout'})
    redirect_url = reverse('account:login') + '?' + query_params
    return redirect(redirect_url)