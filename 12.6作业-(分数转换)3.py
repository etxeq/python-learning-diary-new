score = int(input("请输入你得分数:"))
if 100 >= score >= 90:
    print("A")
elif 90 > score >= 80:
    print("B")
elif 80 > score >= 70:
    print("c")
elif 70 > score >= 60:
    print("D")
elif 60 > score >= 0:
    print("E")
elif 100 < score > 0:
    print("输入错误!")
input("按回车键退出")