Python 3.14.7 (tags/v3.14.7:823f032, Aug  5 2026, 10:51:32) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> member = ["到此一游","黑羽求白","与君绝","sinvk"]
>>> for each in member:
...     print(each,len(each))
... 
...     
到此一游 4
黑羽求白 4
与君绝 3
sinvk 5
>>> score = int(input("请输入你得分数:"))
请输入你得分数:
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    score = int(input("请输入你得分数:"))
ValueError: invalid literal for int() with base 10: ''
>>> score = int(input("请输入你得分数:"))
请输入你得分数:9
>>> 
>>> 
===== RESTART: C:/Users/heiyu/OneDrive/Desktop/python学习日志/12.6作业-(分数转换)1.py ====
请输入你得分数:96
A
>>> 
===== RESTART: C:/Users/heiyu/OneDrive/Desktop/python学习日志/12.6作业-(分数转换)2.py ====
请输入你得分数:99
A
>>> 
===== RESTART: C:/Users/heiyu/OneDrive/Desktop/python学习日志/12.6作业-(分数转换)1.py ====
请输入你得分数:96
A
>>> 
===== RESTART: C:/Users/heiyu/OneDrive/Desktop/python学习日志/12.6作业-(分数转换)1.py ====
请输入你得分数:101
输入错误!

===== RESTART: C:/Users/heiyu/OneDrive/Desktop/python学习日志/12.6作业-(分数转换)2.py ====
请输入你得分数:69
D

===== RESTART: C:/Users/heiyu/OneDrive/Desktop/python学习日志/12.6作业-(分数转换)3.py ====
请输入你得分数:101
输入错误!
