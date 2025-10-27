import streamlit as st
import random
images = [
    {
        'title': '予你🎧',
        'url': 'https://music.163.com/song/media/outer/url?id=1895330088.mp3',
        'parm': '专辑封面',
        'photo': 'https://p1.music.126.net/yxVm_vRFOode6yP67NmMcA==/109951166625738075.jpg?param=200y200',
        'author': '队长',
        'time': '3:51⏱'
    },
    {
        'title': '嗜好🎧',
        'url': 'https://music.163.com/song/media/outer/url?id=1391891631.mp3',
        'parm': '专辑封面',
        'photo': 'https://p2.music.126.net/J6HaJjtgv-yVVjyUm-h-AA==/109951164373633387.jpg?param=200y200',
        'author': '颜人中',
        'time': '4:44⏱'
     },
    {
        'title': '罗生门🎧',
        'url': 'https://music.163.com/song/media/outer/url?id=1456890009.mp3',
        'parm': '专辑封面',
        'photo': 'https://p2.music.126.net/yN1ke1xYMJ718FiHaDWtYQ==/109951165076380471.jpg?param=200y200',
        'author': '张子豪',
        'time': '4:03⏱'
    },
     {
        'title': '两难🎧',
        'url': 'https://music.163.com/song/media/outer/url?id=2163210456.mp3',
        'parm': '专辑封面',
        'photo': 'https://p1.music.126.net/Qvenb5t_hL37b7hRfscjaw==/109951169686160429.jpg?param=200y200',
        'author': '加木',
        'time': '2:50⏱'
    },
    {
        'title': '烂房间🎧',
        'url': 'https://music.163.com/song/media/outer/url?id=2751398248.mp3',
        'parm': '专辑封面',
        'photo': 'https://p1.music.126.net/md4h6JjSiFcOmIgwSnYDRA==/109951172153520263.jpg?param=200y200',
        'author': '赵太阳',
        'time': '2:48⏱'
    }
    
]
if 'ind' not in st.session_state:
    st.session_state['ind'] = 0
if 'shuffle' not in st.session_state:
    st.session_state['shuffle'] = False
def nextImg():
      if st.session_state['shuffle']:
           current_ind = st.session_state['ind']
           candidate_inds = [i for i in range(len(images)) if i != current_ind]
           st.session_state['ind'] = random.choice(candiadate_inds)
      else:
           st.session_state['ind'] = (st.session_state['ind'] + 1) % len(images)
def prevImg():
           st.session_state['ind'] = (st.session_state['ind'] - 1) % len(images)
st.title('🎶简易音乐播放器')
st.subheader('使用Streamlit 制作的简单音乐播放器，支持切歌和基本播放控制')
st.session_state['shuffle'] = st.checkbox('🔀开启随机播放', value=st.session_state['shuffle'])
col_covel, col_info = st.columns([1,2], gap='medium')
with col_covel:
      current = images[st.session_state['ind']]
      st.image(current['photo'], width=200)
      st.caption(current['parm'])
with col_info:
      st.subheader(current['title'])
      st.write(f"歌手: {current['author']}")
      st.write(f"时长: {current['time']}")
      c1, c2 = st.columns(2)
      with c1:
          st.button('⏮上一首', on_click=prevImg, use_container_width=True)
      with c2:
          st.button('⏭下一首', on_click=nextImg, use_container_width=True)
st.audio(current['url'])
