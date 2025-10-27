import streamlit as st

st.set_page_config(page_title='视频网络',page_icon='🎥')


st.subheader("🔎展示视频")

video_url = [{
    'url':'https://upos-sz-mirrorcosov.bilivideo.com/upgcxcode/57/68/33335346857/33335346857-1-192.mp4?e=ig8euxZM2rNcNbRVhwdVhwdlhWdVhwdVhoNvNC8BqJIzNbfq9rVEuxTEnE8L5F6VnEsSTx0vkX8fqJeYTj_lta53NCM=&nbs=1&deadline=1761302170&oi=771356656&og=ali&mid=0&uipk=5&platform=html5&trid=9fda86479a954752ae30c458074480dh&gen=playurlv3&os=cosovbv&upsig=805470445f008692cede38795647cff4&uparams=e,nbs,deadline,oi,og,mid,uipk,platform,trid,gen,os&bvc=vod&nettype=0&bw=661633&buvid=&build=0&dl=0&f=h_0_0&agrr=1&orderid=0,1',
    'title':'💎海绵宝宝第一部',
    'episode':'1',
    'introduction':'🌸记录在比奇堡的生活,主要围绕海绵宝宝 蟹老板 章鱼哥等人物展开叙述。'
   
    },{
    'url':'https://upos-sz-mirrorcosov.bilivideo.com/upgcxcode/23/42/33262864223/33262864223-1-192.mp4?e=ig8euxZM2rNcNbRjhbdVhwdlhWTghwdVhoNvNC8BqJIzNbfq9rVEuxTEnE8L5F6VnEsSTx0vkX8fqJeYTj_lta53NCM=&oi=771356656&platform=html5&mid=0&deadline=1761303615&os=cosovbv&trid=f4471d33a8064ec398c66c297ec4824h&uipk=5&nbs=1&gen=playurlv3&og=hw&upsig=0a97b2485905248ab67b03cc486971c7&uparams=e,oi,platform,mid,deadline,os,trid,uipk,nbs,gen,og&bvc=vod&nettype=0&bw=1306713&dl=0&f=h_0_0&agrr=1&buvid=&build=0&orderid=0,1',
    'title':'💎sora2让八国联军向大清割地',
    'episode':'2',
    'introduction':'🌻记录了sora2让八国联军操作的行为。'
    
    },{
    'url':'https://upos-sz-mirrorcosov.bilivideo.com/upgcxcode/48/85/33321848548/33321848548-1-192.mp4?e=ig8euxZM2rNcNbRVhwdVhwdlhWdVhwdVhoNvNC8BqJIzNbfq9rVEuxTEnE8L5F6VnEsSTx0vkX8fqJeYTj_lta53NCM=&deadline=1761303719&uipk=5&trid=b8e0dd392d5c47a38841f2deb7c4bcdh&mid=0&nbs=1&platform=html5&gen=playurlv3&os=cosovbv&oi=771356656&og=ali&upsig=4eb50d96ff17009340e8bbb49dd2cbe5&uparams=e,deadline,uipk,trid,mid,nbs,platform,gen,os,oi,og&bvc=vod&nettype=0&bw=454897&build=0&dl=0&f=h_0_0&agrr=1&buvid=&orderid=0,1',
    'title':'💎《原神》克雷薇角色pv-「玫色约定」',
    'episode':'3',
    'introduction':'🌷描述原神的角色-克雷薇。'
    
    }
]

if'ind' not in st.session_state:
    st.session_state['ind'] = 0

st.title(video_url[st.session_state['ind']]['title'] + '-第' + video_url[st.session_state['ind']]['episode'] + '集')
st.video(video_url[st.session_state['ind']]['url'])
st.text(video_url[st.session_state['ind']]['introduction'])

c1, c2, c3 = st.columns(3)

def play(arg):
    st.session_state['ind'] = int(arg) 

for i in range(len(video_url)):
    st.button('第' + str(i + 1) + '集',use_container_width=True,on_click=play,args=([i]))
