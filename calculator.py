def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "错误：不能除以零"
    return a / b

def calculator():
    print("简单计算器")
    print("选择运算：")
    print("1. 加法 (+)")
    print("2. 减法 (-)")
    print("3. 乘法 (*)")
    print("4. 除法 (/)")
    print("5. 退出")
    
    while True:
        choice = input("\n输入选择 (1-5): ")
        
        if choice == '5':
            print("退出计算器")
            break
            
        if choice in ['1', '2', '3', '4']:
            try:
                num1 = float(input("输入第一个数字: "))
                num2 = float(input("输入第二个数字: "))
                
                if choice == '1':
                    result = add(num1, num2)
                    print(f"{num1} + {num2} = {result}")
                elif choice == '2':
                    result = subtract(num1, num2)
                    print(f"{num1} - {num2} = {result}")
                elif choice == '3':
                    result = multiply(num1, num2)
                    print(f"{num1} * {num2} = {result}")
                elif choice == '4':
                    result = divide(num1, num2)
                    print(f"{num1} / {num2} = {result}")
                    
            except ValueError:
                print("错误：请输入有效的数字")
        else:
            print("无效选择，请选择 1-5")

if __name__ == "__main__":
    calculator()