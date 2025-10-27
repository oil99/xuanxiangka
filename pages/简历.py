import streamlit as st

st.set_page_config(page_title="个人简历生成器", page_icon="", layout="wide")
st.title("🍯大乔简历生成器")
st.markdown('#### 使用Streamlit创建您的个性化简历')

c1,c2 = st.columns([1,2])

with c1:
    st.subheader('个人信息表单')
    st.markdown('***')
    name = st.text_input('姓名', autocomplete='name')
    age = st.text_input('年龄')
    job = st.text_input('职位', placeholder='')
    skill = st.text_input('技能', '')
    partner = st.text_input('伴侣', '')
    
    from datetime import datetime, timedelta
    date = st.date_input("出生日期", value=None)
    data = st.write("大乔的出生日期是:", date)
    
    def my_format_func(option):
        return f'{option}'
    sex = st.subheader('🍇性别')
    sex = st.radio('选择大乔的性别：', ['男', '女'], format_func=my_format_func)

    def my_format_func(option):
        return f'{option}'
    skills = st.multiselect(
    '选择大乔的技能',
    ['鲤跃之潮', '宿命之海', '绝断之桥', '漩涡之门', '绽放之舞', '甜蜜恋风'],
    ['鲤跃之潮'],
    format_func=my_format_func,
    )
    st.write('大乔的技能是:', skills)
    colors = st.multiselect(
    '选择大乔喜欢的颜色',
    ['红色', '紫色', '蓝色', '黑色', '粉色'],
    default=['紫色'],
    max_selections=2)
    format_func=lambda option:option
    st.write('大乔喜欢的颜色是:', colors)
    def my_format_func(option):
        return f'{option}'
    pet = st.selectbox(
    '选择大乔养的宠物',
    ['小猫', '小狗', '小兔'],
    label_visibility='collapsed'
)
    st.write(f'大乔养的宠物的是{pet }')
    import streamlit as st
    from datetime import datetime, time
    values = st.slider(
    '一技能控制时间范围',
    0.0, 100.0, (0.0, 2.5))
    st.write('你选择的范围是：', values)
    values = st.slider(
    '二技能控制时间范围',
    0.0, 100.0, (0.0, 5.0))
    st.write('你选择的范围是：', values)
    values = st.slider(
    '三技能控制时间范围',
    0.0, 100.0, (0.0, 3.0))
    st.write('你选择的范围是：', values)
    values = st.slider(
    '四技能控制时间范围',
    0.0, 100.0, (0.0, 8.0))
    st.write('你选择的范围是：', values)
    my_range = range(1, 21)
    numbers = st.select_slider('大乔对小猫的心动值', options=my_range, value=10)
    st.write('你选择了 %s 个心动' % numbers, numbers * ":hearts:")
    
    st.subheader("🐬大乔简介")
    introduce=st.text_area(
        label='大乔介绍：',placeholder='介绍')
    import streamlit as st
    import pandas as pd
    from io import StringIO

    photo = st.file_uploader('上传个人照片')
    if photo is not None:
        bytes_data = photo.getvalue()

with c2:
    st.title('🎨大乔简历实时浏览')
    st.markdown('***')
    st.title(f'{name}')
    a1,a2 = st.columns(2)
    with a1:
        if photo:
            st.image(photo,width = 500)
        
        st.text(f'职位:{job}' )
        st.text(f'伴侣:{partner}')
        st.text(f'技能:{skill}')
        st.text(f'出生日期:{date}')
    with a2:
        st.text(f'性别:{sex}' )
        st.text(f'年龄:{age}' )
        st.write(f'大乔喜欢的颜色:{",".join(colors)}' )
        st.text(f'大乔养的宠物:{pet}' )
        
    st.markdown('***')
    st.title('大乔简介')
    st.write("",introduce)
    st.subheader('技能详情')
    if skills:
        for skill in skills:
            st.write(skill)

        
                           
