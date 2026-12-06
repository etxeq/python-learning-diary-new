score = int(input("请输入你得分数:"))
if 100 >= score >= 90:
    print("A")
else:
    if 90 > score >= 80:
        print("B")
    else:
        if 80 > score >= 70:
            print("c")
        else:
            if 70 > score >= 60:
                print("D")
            else:
                if 60 > score >= 0:
                    print("E")
                else:
                    if 100 < score > 0:
                        print("输入错误!")
input("按回车键退出")
                    
