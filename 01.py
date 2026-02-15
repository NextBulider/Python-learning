money=50000
name=None
name=input("请输入你的名字:")
input("账号:")
keyword=input("密码:")
def main():
    print("------主菜单------")
    print(f"尊贵的{name}先生,欢迎来到工商银行ATM")
    print("查询余额 输入1")
    print("存款 输入2")
    print("取款 输入3")
    print("退出 输入4")
    return input("请输入选项:")
def yu_e(show):
    if show:
        print("-------查询余额------")
    print(f"尊贵的{name}先生,您的余额为{money}元")
def cun(num):
    global money
    money += num
    print(f"恭喜您已存入{num}元")
def qu(num):
    global money
    money -=num
    print(f"您已取出{num}元")

while True:
    if keyword!="ccy123456":
        print("密码错误")
        break
    k=main()
    if k=="1":
        yu_e(1)
    elif k=="2":
        num=int(input("存入:"))
        cun(num)
        yu_e(False)
    elif k=="3":
        num=int(input("取出:"))
        if money>=num:
            qu(num)
            yu_e(False)
        else:
            print(f"抱歉,余额不足,当前余额为{money}元")
    else:
        print("程序退出")
        break

