"""游戏进入程序"""
while True:
    command = input("请输入指令(输入's'进入):")
    if command == 's':
        break
    else:
        print(f"正在执行指令{command}...")

input("按回车键退出")
