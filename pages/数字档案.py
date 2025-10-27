import streamlit as st

st.title("我的第一个Streamlit应用")
st.header("第二章 文本展示元素🍧🍧🍧",help="这是第二章的内容")
st.subheader("2.1 文本类")
st.text("Hello world!🍿🍿🍿")

st.title("代码部分")

str='''
a=1
b=2
print(a+b)
'''


st.code(str,language=None)
st.caption('这是Python代码')
st.code(str,language="python",line_numbers=True)

st.markdown('***')
st.markdown('# Markdown语法')
st.markdown('## 标题')

st.markdown('*斜体*')
st.markdown('**:blue[粗体]**')

st.markdown('***')
st.markdown('''- python
- java
- c''')

st.markdown('***')
st.markdown('''1. 第一项 
2. 第二项 
3. 第三项''')

st.markdown('***')
st.markdown('''
| 表头1 | 表头2 |
| :-: | :-: |
| 单元格1 | 单元格2 |
| 单元格3 | 单元格4 |''')

import pandas as pd
import streamlit as st

data = {
    '1号门店':[568, 868, 670, 884, 144],
    '2号门店':[820, 884, 768, 524, 709],
    '3号门店':[577, 532, 996, 929, 694],
}

st.markdown('# 📸xixi照相馆📸')
st.image("https://img.zx123.cn/Resources/zx123cn/uploadfile/2016/1111/f56068c6c8f0e2c9e2dc4e89f62b1c7b.jpg")
st.markdown('## 📌基础信息')
st.markdown('注册时间:2025-10-20 | 经营状况:👌良好')
st.markdown('## 拍照类型')
st.markdown('#### 个人照',help="包括个人写真以及生日写真")
st.markdown('#### 团体照',help="两个人及以上的团体照和写真")

import streamlit as st  


st.subheader('收入情况')
st.metric(label="当日收入（元）", value="1500", delta="100")

st.subheader('拍摄风格占比')

c1, c2, c3 = st.columns(3)
c1.metric(label="田园风", value="45%", delta="2%")
c2.metric(label="古风", value="30%", delta="6%")
c3.metric(label="其他", value="25%", delta="1%")

st.subheader('员工情况(人)')
st.metric(label="员工人数", value="12", delta="1", label_visibility='hidden')  

st.markdown('## 🔊任务日志')
import pandas as pd   
import streamlit as st  

data = {
    '古装照':[3, 1, 3, 6, 2],
    '生日写真':[10, 1, 3, 5, 3],
    '亲子团体照':[2, 5, 7, 9, 6],
}
# 定义数据框所用的索引
index = pd.Series(['20日', '21日', '25日', '26日', '30日'], name='10月份')
# 根据上面创建的data和index，创建数据框
df = pd.DataFrame(data, index=index)

st.subheader('预约任务（个）')
st.dataframe(df)

import pandas as pd   # 导入Pandas并用pd代替
import streamlit as st  # 导入Streamlit并用st代表它

# 定义数据,以便创建数据框
data = {
    '1号门店':[568, 868, 670, 884, 144],
    '2号门店':[820, 884, 768, 524, 709],
    '3号门店':[577, 532, 996, 929, 694],
}
# 定义数据框所用的索引
index = pd.Series(['01月', '02月', '03月', '04月', '05月'], name='月份')

st.title("👸用户评价🤴")
st.header("优点")
st.text('''对拍摄技术给予肯定和赞美''') 
st.header("缺点")
st.text('''拍摄风格还需要更新和增加''')

st.markdown('## 🍇最新代码成果')
def matrix_breach():
    while True:
        if detect_vulnerability():
            exploit()
            return"ACCESS GRANTED"
        else:
            stealth_evade()

st.markdown('**:green[>>SYSTEM HESSAGE:]下一个任务目标已解锁...**')
st.markdown('**:green[>>TARGET:]升级拍照风格和增加类型**')
st.markdown('**:green[>>TIME:]2025-10-20**')
