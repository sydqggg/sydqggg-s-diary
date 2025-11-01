import re

# content = "Hello 1234567 World_This is a Regex Demo"
# result = re.match('^Hello\s(\d+)\sWorld' , content)
# print(result)
# print(result.group())
# print(result.group(1))
# print(result.span())

# content = "Hello 123 4567 World_This is a Regex Demo"
# result = re.match('^Hello.*Demo$' , content)
# print(result)
# print(result.group())
# print(result.span())

# content = "Hello 1234567 World_This is a Regex Demo"
# result = re.match('^He.*(\d+).*', content)
# reslut2 = re.match('^He.*?(\d+).*', content)
# print(result)
# print(result.group(1))
# 贪婪匹配 ( .* )
# print(reslut2)
# print(reslut2.group(1))
# 非贪婪匹配 ( .*? , 匹配换行符以外的字符，在re.match后增加参数re.S可修复)

#re.I  忽略大小写
#re.M  多行模式
#re.U  处理Unicode字符串

# 20251101 - 正则表达式初试