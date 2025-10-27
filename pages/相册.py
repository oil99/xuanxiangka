import streamlit as st

st.set_page_config(page_title='宠物', page_icon='🐾')

images = [
    {
        'url': 'https://cdn.pixabay.com/photo/2023/07/05/04/45/european-shorthair-8107433_1280.jpg',
        'parm':'猫'
    },
    {
        'url': 'https://i2.qhimg.com/t0178fa202cb7d2b640.jpg',
        'parm':'狗'
    },
    {
        'url':'https://imgs.cwgv.com.tw/pic/2023-01-07-1673057590.jpg',
        'parm':'兔子'
    }
    
]

if 'ind' not in st.session_state:
    st.session_state['ind']=0
    

def nextImg():
    st.session_state['ind'] = (st.session_state['ind']+1) % len(images)

st.image(images[st.session_state['ind']]['url'],caption=images[st.session_state['ind']]['parm'])

    
def lastImg():
    st.session_state['ind'] = (st.session_state['ind']-1) % len(images)

c1, c2 = st.columns(2)

with c1:
     st.button('上一张',on_click=lastImg,use_container_width=True)

with c2:
     st.button('下一张',on_click=nextImg,use_container_width=True)

