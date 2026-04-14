from django.shortcuts import render, HttpResponse
from django.http import JsonResponse
import json, threading, time, datetime
import numpy as np
import pandas as pd
import logging
import requests


from main.views import user_require
from P0014 import model

# Create your views here.

programName = 'python'
log_filename = 'python-'+ datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S.log")
logging.basicConfig(filename='D:\\Logs\\'+log_filename,
                        level=logging.INFO,
                        format='[%(asctime)s %(levelname)-8s] %(message)s',
                        datefmt='%Y%m%d %H:%M:%S')


#網站入口
@user_require
def main(request):
    if request.method == 'GET':

        #my_car = request.session['user']
        user = request.user
        return render(request,'P0014/main.html',{"user": user})
        


    
    
    
