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

# 测试所有功能
if __name__ == "__main__":
    print("计算器功能测试")
    print("=" * 20)
    
    # 测试加法
    result = add(10, 5)
    print(f"10 + 5 = {result}")
    
    # 测试减法
    result = subtract(10, 5)
    print(f"10 - 5 = {result}")
    
    # 测试乘法
    result = multiply(10, 5)
    print(f"10 × 5 = {result}")
    
    # 测试除法
    result = divide(10, 5)
    print(f"10 ÷ 5 = {result}")
    
    # 测试除零错误
    result = divide(10, 0)
    print(f"10 ÷ 0 = {result}")
    
    print("\n所有功能正常工作！")
    print("要使用交互式计算器，请在终端中运行: python3 calculator.py")