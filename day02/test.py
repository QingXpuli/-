def multiply_numbers(numbers):
    """计算一组数字的乘积。"""
    result = 1
    for number in numbers:
        result *= number
    return result

if __name__ == "__main__":
    input_values = input('请输入用空格分隔的数字：')
    nums = [float(x) for x in input_values.split() if x.strip()]
    if not nums:
        print('没有输入数字，请重新运行程序并输入至少一个数字。')
    else:
        print(f"输入数字 {nums} 的乘积是: {multiply_numbers(nums)}")
