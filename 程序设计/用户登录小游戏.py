"""用户登录程序"""
count = 3
password = "到此一游.H"
while count:
    passwd = input("请输入密码:")
    if passwd == password:
        print("密码正确，正在进入程序...")
        break
    elif "*" in passwd:
        print("密码中不能含'*'号您还有",count,"次机会!",end="")
        continue
    else:
        print("密码错误!您还有",count-1,"次机会!",end="")
        count -= 1


input("按回车键退出")
