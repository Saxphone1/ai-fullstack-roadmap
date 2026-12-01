
#  python基础
#  变量、条件判断、循环、字符串、列表、字典

## 变量

查看数据类型的⽅法： type()
```python

a = 1
>>>type(a) # <class 'int'> -- 整型

b = 1.1
>>>type(b) # <class 'float'> -- 浮点型

c = True
>>>type(c) # <class 'bool'> -- 布尔型

d = '12345'
>>>type(d) # <class 'str'> -- 字符串

e = [10, 20, 30]
>>>type(e) # <class 'list'> -- 列表

f = (10, 20, 30)
>>>type(f) # <class 'tuple'> -- 元组
# 类似列表，元组用 () 标识。内部元素用逗号隔开。但是元组不能二次赋值，相当于只读列表。

h = {10, 20, 30}
>>>type(h) # <class 'set'> -- 集合

g = {'name': 'TOM', 'age': 20}
>>>type(g) # <class 'dict'> -- 字典
# 列表是有序的对象集合，字典是无序的对象集合。
```

## 条件判断

# input接受的是字符串，要和18做判断，就要把字符串转化成int类型
**实例**

```python
age = int(input('请输⼊您的年龄：'))
if age >= 18:
    print(f'您的年龄是{age},已经成年，可以上⽹')
else:
    print(f'你个{age}岁的小屁孩，一边玩去')
```

**实例**
```python
age = int(input('请输⼊您的年龄：'))
if age < 18:
    print('童⼯⼀枚')
elif age >= 18 and age <= 60:
# age >= 18 and age <= 60 可以化简为 18 <= age <= 60
    print('合法⼯龄')
elif age > 60:
    print('可以退休')
```

# 三目运算
**实例**

```python
a = 1
b = 2
c = a if a > b else b
print(c)
```

## 循环

### 循环控制语句
| 控制语句 | 描述 |
| --- | --- |
| break 语句 | 在语句块执行过程中终止循环，并且跳出整个循环 |
| continue 语句 | 在语句块执行过程中终止当前循环，跳出该次循环，执行下一次循环。 |
| pass 语句 | pass是空语句，是为了保持程序结构的完整性。 |

```python
num = 1
result = 0
while num <= 100:
    result += num
    num+=1
print(result)
```
九九乘法口诀表
```python
j = 1
while j <= 9:
    i = 1
    while i<=j:
        print(f'{i}*{j}={i*j}',end='\t')
        i += 1
    print()
    j += 1
```

# while...else
Python中的循环可以和else配合使用，else下方缩进的代码指的是**当循环正常结束之后要执行的代码**。

```python
while 条件:
    条件成立重复执行的代码
else:
    循环正常结束之后要执行的代码
```
# for...in...循环
> **Python for循环可以遍历任何序列的项目，如一个列表或者一个字符串。**
> for-in遍历的对象必须是**可迭代**对象。

### 语法规则
```python
for 临时变量 in 待处理数据集:
	重复执行代码
```
**实例**
```python
# 遍历字符串
for i in 'Python':     # 第一个实例
    print(i)
```
> 可以看出for循环是将字符串的内容**依次取出**，所以for循环也被称之为**遍历循环**


# range()函数
> for循环本质上是遍历**“序列类型”**，但是，使用**range**函数，可以获得一个简单的**数字序列**

**语法：**
```python
range(num)
# 获得一个从0开始，到num结束的数字序列(不含num本身)
# 例如range(5),获得的数据是[0,1,2,3,4]

range(num1,num2)
# 获取一个从num1开始，到num2结束的数字序列(不含num2本身)
# 例如range(2,8)，获得的数据是[2,3,4,5,6,7]
 
range(num1,num2,step)
# 获取一个从num1开始，到num2结束的数字序列(不含num2本身)
# step 为步长，默认为1
# 例如range(1,10,2)，获取到的数据是[1,3,5,7,9]

num1 = 10
num2 = 0
range(num1,num2,-1)
# 从10到1,依次打印,（不含num2本身）
# range(10,0,-1),获取到的数据是[10,9,8,7,6,5,4,3,2,1]
```
## 实例
```python
# 输出0~9
for i in range(10):
    print(i)
    
# 输出1~100
for i in range(1,101)

# 输出1~100，每次跳过一个数字
for i in range(1,101,2):
    print(i)
```

## 字符串操作

### 字符串的输入输出
**格式化输出**
```python
name = "TOM"
age = 18
heigth = 180.5

print("我的名字是%s"%name)
print("我今年%d岁了"%age)
print("我的身高是%.2f"%heigth)
print("大家好，我叫{},我今年{}岁，我的升高是{}".format(name,age,heigth))
print(f"大家好，我叫{name},我今年{age}岁，我的升高是{heigth}")
```

### 字符串中的切片
> **切⽚是指对操作的对象截取其中⼀部分的操作。字符串、列表、元组都⽀持切⽚操作**

- 不包含结束位置下标对应的数据， 正负整数均可；
- 步⻓是选取间隔，正负整数均可，默认步⻓为1。
```python
name = "hellopython"
print(name[2:5])    # 从2开始，到5结束(不会拿到5本身)
print(name[2:5:1])  # 从2开始，到5结束，步长为1(不会拿到5本身)
print(name[:5])     # 从0开始，下表为5结束(不会拿到本身)
print(name[1:])     # 从1开始，一直到结束
print(name[:])      # 拿取所有
print(name[::2])    # 从0开始，步长为2，拿取所有
print(name[:-1])    # 从0开始，到最后一个数结束(-1代表最后一个数，不包含-1本身)
print(name[-4:-1])  # 从倒数第四个开始，到倒数第一个结束(不包含-1本身)
print(name[::-1])   # 从-1开始，倒着打印字符串，步长为1
print(name[::-2])   # 从-1开始，倒着打印字符串，步长为2

# 结果：
# llo
# llo
# hello
# ellopython
# hellopython
# hloyhn
# hellopytho
# tho
# nohtypolleh
# nhyolh
```

## 列表

```
**元组内的直接数据如果修改则⽴即报错**
**但是如果元组⾥⾯有列表，修改列表⾥⾯的数据则是⽀持的。**
```python
tuple2 = (10, 20, ['aa', 'bb', 'cc'], 50, 30)
print(tuple2[2]) # 访问到列表
# ['aa', 'bb', 'cc']
tuple2[2][0] = 'aaaaa'
print(tuple2)
# (10, 20, ['aaaaa', 'bb', 'cc'], 50, 30)
```

- **del 同样支持**

**当创建的元组不再使用时，可以通过 del 关键字将其删除**
```python
tup = ("python"，"yyds")
print(tup)
del tup
print(tup)
```

## 字典

**字典(Dictionary)是Python提供的一种常用的数据结构，由键（key）和值（value）成对组成，键和值中间以冒号：隔开，项之间用逗号隔开，整个字典由大括号{}括起来**。
##### get()
**使用字典对象的get()方法可以获取指定”键“对应的”值”，并且可以在指定“键“不存在的时候返回指定值，如果不指定，则默认返回None。相对于上文的方法，该方法更安全。**
```python
# 字典序列.get(key, 默认值)
dict1 = {'name': '张三', 'age': 20, 'gender': '男'}
print(dict1.get('name')) # 张三
print(dict1.get('id', 110)) # 110
print(dict1.get('id')) # None
```
##### keys()**查找所有的键**
```python
dict1 = {'name': '张三', 'age': 20, 'gender': '男'}
print(dict1.keys()) # dict_keys(['name', 'age', 'gender'])
```
##### values()查找所有的值
```python
dict1 = {'name': '张三', 'age': 20, 'gender': '男'}
print(dict1.values()) # dict_values(['张三', 20, '男'])
```
##### items()
```python
dict1 = {'name': '张三', 'age': 20, 'gender': '男'}
print(dict1.items()) # dict_items([('name', '张三'), ('age', 20), ('gender','男')])
```
### 增加与修改数据
#### 字典序列[key] = 值
> **注意：如果key存在则修改这个key对应的值；如果key不存在则新增此键值对。**

```python
dict1 = {'name': '张三', 'age': 20, 'gender': '男'}
dict1['name'] = '李四'
print(dict1)
# 结果：{'name': '李四', 'age': 20, 'gender': '男'}

dict1['id'] = 110
print(dict1)
# {'name': '李四', 'age': 20, 'gender': '男', 'id': 110}
```
> **注意：字典为可变类型。**

#### update()方法添加键值对
**字典对象的update()方法，可以将另一个字典全部添加到当前字典中，如果两个字典中存在相同的“键”，则以另一个字典中的“值”为准，对当前字典进行更新。**
```python
a_dict = { 'ranking': [98, 97] ,  'age': 24 ,  'name': 'DYX' ,  'sex': 'male' }
#字典中的“值”可以是列表、数字、字符串元组等等,是很宽泛的
#字典中的“键”要注意不能使用列表、集合、字典作为字典的“键”
print(a_dict.items())
#dict_items([('sex', 'male'), ('age', 24), ('name', 'DYX'), ('ranking', [98, 97])])
a_dict.update( {'a':'a','b':'b'} )  
print(a_dict)  #查看添加后的字典
#{'sex': 'male', 'age': 24, 'ranking': [98, 97], 'name': 'DYX', 'a': 'a', 'b': 'b'}
```
### 删除数据
#### del：**删除字典或删除字典中指定键值对**
```python
dict1 = {'name': '张三', 'age': 20, 'gender': '男'}
del dict1['gender']
print(dict1)
# {'name': '张三', 'age': 20}

del(dict1)
print(dict1)
# NameError: name 'dict1' is not defined
```
#### clear():**清空字典**
```python
dict1 = {'name': '张三', 'age': 20, 'gender': '男'}
dict1.clear()
print(dict1) # {}
```
#### pop()方法
**pop()方法删除并返回指定“键”的元素。**
```python
dict1 = {'name': '张三', 'age': 20, 'gender': '男'}
dict1.pop('name')
print(dict1) # {}
```
## for循环遍历字典
### 遍历字典的key
```python
dict1 = {'name': '张三', 'age': 20, 'gender': '男'}
for key in dict1.keys():
    print(key)
# name
# age
# gender
```