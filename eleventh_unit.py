# 正则表达式
import re
text = "Hello 123 World 456 HelloContact: john_doe123@gmail.com"
# match 从开头进行匹配
# result = re.match(r"Hello", text)
# print(result.group())

# result = re.search(r"\d+", text)
# print(result.group())

# search 搜索整个字符串，只返回第一个匹配的对象
# result = re.search(r"\d+", text)
# print(result)
# print(result.group())

# findall -- 找到所有匹配
# result = re.findall(r"\d+", text)
# print(result)
# for item in result:
#     print(item)


# sub 替换
# re.sub(r"\d+","xxx",text)
# print(text)
# print(re.sub(r"\d+","xxx",text))

# split -- 分割


# 元字符	          含义	                示例
# .	              匹配任意单个字符（除换行）	a.c → "abc", "a1c"
# result = re.findall(r"e.l", text)
# print(result)
# ^	              匹配字符串开头	        ^Hello
# result = re.findall(r"^H",text)
# print(result)
# $	              匹配字符串结尾	        world$
# result = re.search(r"d$",text)
# 需要了解一下正则表达式的贪婪模式
# print(result)
# result = re.search(r"\bH\w*o\b", text)
# print(result.group())

# *	              匹配前一个字符 0次或多次	ab* → "a", "ab", "abb"
# +	              匹配前一个字符 1次或多次	ab+ → "ab", "abb"
# ?	              匹配前一个字符 0次或1次	ab? → "a", "ab"
# {n}	          恰好匹配 n 次	        a{3} → "aaa"
# {n,}	          至少 n 次	            a{2,} → "aa", "aaa"...
# {n,m}	          匹配 n 到 m 次	        a{1,3} → "a", "aa", "aaa"
# []	          字符集，匹配其中任意一个   [abc] → "a" 或 "b" 或 "c"
# [^]	          否定字符集	            [^abc] → 非 a,b,c 的字符
# |	              或（分支）	            cat|dog
# ()	          分组，捕获匹配内容	    (ab)+ → "ab", "abab"
# result = re.findall("\b \w* (el|lo) \w * \b",text)
# print(result)

# 序列	匹配内容
# \d	数字 [0-9]
# \D	非数字 [^0-9]
# \s	空白字符（空格、\t、\n、\r、\f）
# \S	非空白字符
# \w	单词字符 [a-zA-Z0-9_]
# \W	非单词字符
# \b	单词边界
# \B	非单词边界
# \\	反斜杠本身

# 是否使用贪婪模式
# *	     贪婪	    尽可能多匹配
# *?	 非贪婪	尽可能少匹配

# +	     贪婪	    尽可能多匹配
# +?	 非贪婪	尽可能少匹配
# ?	     贪婪	    尽可能多匹配
# ??	 非贪婪	尽可能少匹配
# {n,m}	 贪婪	    尽可能多匹配
# {n,m}? 非贪婪	尽可能少匹配





# print(re.split(r"\s", text))







# 正则表达式