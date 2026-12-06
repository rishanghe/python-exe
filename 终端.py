import os
import subprocess




print("终端(1)")
print("要想在此终端输入文件路径,文件名不能有空格的,不然可能会识别成一个命令\n反斜杠最好打两个，不然某些特殊环境可能会报错")
print("本终端只适用于windows,请勿在其他系统上执行,大概率会报错")



while True:
    try:
        g = input("请输入命令:")
        ggg = g.split()
        if len(ggg) == 1:
            match ggg[0]:
                case "计算":
                    print("计算,需要三个参数才能进行运算")
                    print("\n主函数 计算方式 第1个数 第2个数")
                    print("\n可以组成一个运算(仅支持整数运算)\n运算方式有加法、减法、乘法、幂运算,还有除法")
                case "打开":
                    print("打开可以帮助你打开某个文件或者某个exe程序,甚至还能帮你打开网址\n某些exe程序需要输入路径才能正常寻找\n一般需要2个参数\n浏览器需要设置默认浏览器")
                    print("\n1.主函数 需要打开的程序")
                    print("\n2.主函数 路径")
                case "查看文件":
                    print("查看文件可以帮助你查看到某个文件夹的文件\n将调用Windows系统的cmd.exe完成操作")  
                    print("\n主函数 文件夹路径")  
                case "删除文件":
                    print("可以删除某个文件夹中的文件\n将调用windows的cmd.exe执行操作")    
                    print("\n主函数 文件夹路径")   
                case "帮助":
                    print("目前有打开,计算,查看文件,删除文件命令\n请输入对应名称查看具体帮助!")     
                case "退出" | "exit":
                    print("已退出")
                    break
                case _:
                    print(f"❌糟糕…无效的命令'{ggg[0]}',请检查命令是否有效,或者是不是忘加了空格")    
        if len(ggg) == 2:
            match ggg[0]:
                case "打开":
                    try:
                        os.startfile(f'{ggg[1]}')
                    except(OSError,FileNotFoundError):
                        print(f"\n❌糟糕…\n您输入的'{ggg[1]}'似乎不是一个有效的参数,请检查参数是否正确或者更换准确路径")    
                case "查看文件":
                    try:
                        subprocess.Popen(["cmd.exe","/k","dir","/q","/s",ggg[1]])
                    except(OSError,FileNotFoundError):
                        print(f"\n❌糟糕…\n您输入的'{ggg[1]}'似乎不是一个有效的参数,请检查参数是否正确")   
                case "删除文件":
                    try:
                        subprocess.Popen(["cmd.exe","/k","rd","/q","/s",ggg[1]])
                        subprocess.Popen(["cmd.exe","/k","del","/f","/q",ggg[1]])
                    except(OSError,FileNotFoundError):
                        print(f"\n❌糟糕…\n您输入的'{ggg[1]}'似乎不是一个有效的参数,请检查参数是否正确")    
                case "计算":
                    print("❌糟糕… 无效的命令计算要有三个参数,你这里只有一个参数")        
                case _:
                    print(f"❌糟糕…无效的命令'{ggg[0]}',请检查这个命令是否存在或者是否忘记加上了空格?")
        if len(ggg) == 4:
            match ggg[0]:
                case "计算":
                    try:
                        match ggg[1]:
                            case "加法":
                                ggg[2] = int(ggg[2])
                                ggg[3] = int(ggg[3])
                                h = ggg[2] + ggg[3] 
                                print(f"答案是{h}")
                            case "减法":
                                ggg[2] = int(ggg[2])
                                ggg[3] = int(ggg[3])  
                                h = ggg[2] - ggg[3]
                                print(f"答案是{h}")  
                            case "幂运算":
                                ggg[2] = int(ggg[2])
                                ggg[3] = int(ggg[3])
                                h = ggg[2] ** ggg[3]
                                print(f"答案是{h}")
                            case "除法":
                                ggg[2] = int(ggg[2])
                                ggg[3] = int(ggg[3])
                                h = ggg[2] / ggg[3]
                                print(f"答案是{h}")  
                            case "乘法":
                                ggg[2] = int(ggg[2])
                                ggg[3] = int(ggg[3])  
                                h = ggg[2] * ggg[3]
                                print(f"答案是{h}")
                            case _:
                                print(f"\n❌糟糕…您输入的'{ggg[1]}'不合法,造成了不可逆的错误,请检查运算方式是否合法")     
                    except ZeroDivisionError:
                        print(f"❌糟糕…在除法运算过程中,除数等于0,造成了不可逆的错误,这源于你输入了'{ggg[3]}'")           
                    except ValueError:
                        print(f"❌糟糕…在转换成整数类型发生意外错误，你输入的字符串不可以转换成整数，造成了不可逆的错误，请更换你所输入的'{ggg[2]}'或'{ggg[3]}'以修复'")                       
                case _:
                    print("❌糟糕…指令无效，目前有三个参数的只有计算,请仔细检查代码，及时删掉多余的代码或者空格")
        if len(ggg) > 4:
            print("❌糟糕…指令无效,没有命令的参数有这么多,请仔细检查代码！")
        if len(ggg) < 1:
            print("❌糟糕…没有可执行的指令")
        if len(ggg) == 3:
            print("❌糟糕…没有两个参数的可执行命令,请检查是否加了空格或是少写了某个参数")
    except (KeyboardInterrupt,EOFError):
        print(f"检测到中断信号,终端已安全退出！")   
        break     