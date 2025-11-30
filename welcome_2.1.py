import streamlit as st
import time
from datetime import datetime
import random
import json
import os
import base64

# Page configuration
st.set_page_config(
    page_title="Welcome Rolling Paper",
    page_icon="🎉",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS
st.markdown("""
    <style>
        /* 사이드바 완전 숨기기 */
        [data-testid="stSidebar"] {
            display: none;
        }
        
        /* 메인 컨테이너 - 정중앙 배치 */
        .main {
            max-width: 800px;
            margin: 0 auto;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            width: 100%;
        }
        
        /* 환영 메시지 제목 */
        .welcome-message {
            font-size: 32px;
            font-weight: bold;
            color: #000000;
            margin: 30px 0 10px 0;
            text-align: center;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 10px;
        }
        
        .welcome-subtitle {
            text-align: center;
            color: #666;
            font-size: 16px;
            margin-bottom: 5px;
        }
        
        /* 메시지 전체 컨테이너 */
        .message-wrapper {
            display: flex;
            width: 100%;
            margin-bottom: 16px;
            animation: slideUp 0.5s ease-in-out;
            justify-content: center;
        }
        
        /* 메시지 컨테이너 - 왼쪽 (상대방) */
        .message-container-left {
            display: flex;
            gap: 12px;
            width: 100%;
            max-width: 600px;
            padding: 0 20px;
            align-items: flex-start;
            justify-content: flex-start;
        }
        
        /* 메시지 컨테이너 - 오른쪽 (나) */
        .message-container-right {
            display: flex;
            gap: 12px;
            width: 100%;
            padding: 0 20px;
            align-items: flex-start;
            justify-content: flex-end;
            flex-direction: row-reverse;
        }
        
        @keyframes slideUp {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        /* 프로필 사진 */
        .profile-image {
            width: 40px;
            height: 40px;
            min-width: 40px;
            border-radius: 50%;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: bold;
            font-size: 20px;
            color: white;
            border: 2px solid white;
            overflow: hidden;
            flex-shrink: 0;
        }
        
        .profile-image img {
            width: 100%;
            height: 100%;
            object-fit: cover;
        }
        
        /* 메시지 내용 래퍼 */
        .message-content {
            display: flex;
            flex-direction: column;
            max-width: 85%;
        }
        
        /* 메시지 내용 - 왼쪽 정렬 */
        .message-content-left {
            align-items: flex-start;
        }
        
        /* 메시지 내용 - 오른쪽 정렬 */
        .message-content-right {
            align-items: flex-end;
        }
        
        /* 메시지 말풍선 - 왼쪽 */
        .message-bubble-left {
            background-color: #f0f0f0;
            color: #333;
            padding: 10px 14px;
            border-radius: 12px;
            word-break: break-word;
            display: inline-block;
            width: fit-content;
        }
        
        /* 메시지 말풀선 - 오른쪽 */
        .message-bubble-right {
            background-color: #c8f7dc;
            color: #333;
            padding: 10px 14px;
            border-radius: 12px;
            word-break: break-word;
            display: inline-block;
            width: fit-content;
        }
        
        /* 메시지 말풀선 - 노란색 */
        .message-bubble-yellow {
            background-color: #fffacd;
            color: #333;
            padding: 10px 14px;
            border-radius: 12px;
            word-break: break-word;
            display: inline-block;
            width: fit-content;
        }
        
        /* 사용자 이름 */
        .user-name {
            font-weight: bold;
            color: #333;
            margin-bottom: 4px;
            font-size: 13px;
        }
        
        /* 사용자 이름 - 오른쪽 */
        .user-name-right {
            text-align: right;
        }
        
        /* 메시지 텍스트 */
        .message-text {
            line-height: 1.4;
            font-size: 20px;
        }
        
        /* 시간 스탬프 */
        .message-time {
            color: #999;
            font-size: 11px;
            margin-top: 4px;
        }
        
        /* 메시지 영역에 여백 */
        .messages-area {
            padding: 20px 0 50px 0;
            min-height: auto;
            scroll-behavior: smooth;
            width: 100%;
        }
        
        /* 전체 페이지 스크롤 부드럽게 */
        html {
            scroll-behavior: smooth;
        }
        
        body {
            scroll-behavior: smooth;
        }
        
        /* 축하 메시지 */
        .celebration-message {
            text-align: center;
            padding: 60px 20px;
            font-size: 36px;
            font-weight: bold;
            color: #000000;
            animation: bounce 1s infinite;
        }
        
        @keyframes bounce {
            0%, 100% {
                transform: translateY(0);
            }
            50% {
                transform: translateY(-20px);
            }
        }
        
        /* 버튼 스타일 */
        .stButton > button {
            width: 100%;
            height: 40px;
            font-weight: bold;
        }
        
        /* 스크롤 앵커 */
        #scroll-anchor {
            display: block;
            height: 1px;
        }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'auto_play_started' not in st.session_state:
    st.session_state.auto_play_started = False
if 'auto_play_index' not in st.session_state:
    st.session_state.auto_play_index = 0
if 'auto_play_messages' not in st.session_state:
    st.session_state.auto_play_messages = []
if 'music_playing' not in st.session_state:
    st.session_state.music_playing = False

# JSON 파일에서 메시지 로드 함수
@st.cache_data(show_spinner=False)
def load_messages_from_json():
    """messages_new.json에서 메시지 읽어오기"""
    try:
        file_path = "messages_new.json"
        
        if not os.path.exists(file_path):
            st.warning(f"⚠️ {file_path} 파일을 찾을 수 없습니다.")
            return []
        
        # JSON 파일 읽기
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        messages = []
        
        # JSON 데이터 처리
        for item in data:
            name = item.get("name", "").strip()
            message = item.get("message", "").strip()
            image_path = item.get("image_path", "").strip()
            
            # 이름이 있으면 추가 (메시지는 없어도 됨)
            if name:
                messages.append({
                    "name": name,
                    "message": message,
                    "image_path": image_path,
                    "timestamp": datetime.now().strftime("%H:%M:%S")
                })
        
        return messages
    
    except Exception as e:
        st.error(f"❌ 파일 읽기 오류: {str(e)}")
        return []

# 음악 재생 함수
def play_welcome_music():
    """환영 음악 재생"""
    music_file = None
    
    # 지원하는 음악 파일 형식 확인
    supported_formats = ["welcome_music.mp3", "welcome_music.wav", "welcome_music.ogg", "welcome_music.m4a"]
    for file in supported_formats:
        if os.path.exists(file):
            music_file = file
            break
    
    if music_file:
        with open(music_file, 'rb') as f:
            audio_data = f.read()
            audio_base64 = base64.b64encode(audio_data).decode()
            
            # 파일 형식 결정
            ext = os.path.splitext(music_file)[1].lower()
            mime_type_map = {
                '.mp3': 'audio/mpeg',
                '.wav': 'audio/wav',
                '.ogg': 'audio/ogg',
                '.m4a': 'audio/mp4'
            }
            mime_type = mime_type_map.get(ext, 'audio/mpeg')
            
            # HTML5 오디오 플레이어
            # JavaScript로 자동 재생 강제 시도
            st.markdown(f"""
                <audio id="welcome-audio" style="display:none;" preload="auto">
                    <source src="data:{mime_type};base64,{audio_base64}" type="{mime_type}">
                </audio>
                <script>
                    console.log('%c🎵 Welcome Audio System', 'color: green; font-size: 16px; font-weight: bold;');
                    
                    // 약간의 지연 후 재생 시도
                    setTimeout(() => {{
                        const audio = document.getElementById('welcome-audio');
                        console.log('🔍 오디오 엘리먼트:', audio ? '찾음' : '찾지 못함');
                        
                        if (audio) {{
                            audio.volume = 1.0;
                            console.log('🔊 볼륨:', audio.volume);
                            
                            // 첫 번째 시도: 일반 모드
                            console.log('📢 재생 시도 (일반 모드)...');
                            const playPromise = audio.play();
                            
                            if (playPromise !== undefined) {{
                                playPromise
                                    .then(() => {{
                                        console.log('%c✅ 오디오 재생 성공!', 'color: green; font-weight: bold;');
                                    }})
                                    .catch(error => {{
                                        console.log('%c❌ 자동 재생 정책 오류:', 'color: red; font-weight: bold;', error.message);
                                        console.log('💡 팁: 브라우저가 자동 재생을 차단했습니다.');
                                        console.log('💡 해결책: 1) 브라우저 볼륨 확인, 2) 페이지 새로고침, 3) 다른 브라우저 시도');
                                        
                                        // 대체 시도: 음소거 모드
                                        console.log('🔇 음소거 모드로 재시도...');
                                        audio.muted = true;
                                        audio.volume = 1.0;
                                        
                                        const mutedPromise = audio.play();
                                        mutedPromise.then(() => {{
                                            console.log('🔇 음소거 상태 재생 시작, 음소거 해제 시도 중...');
                                            setTimeout(() => {{
                                                audio.muted = false;
                                                console.log('🔊 음소거 해제! 이제 소리가 나야 합니다.');
                                            }}, 200);
                                        }}).catch(mutedError => {{
                                            console.log('%c⚠️ 음소거 모드도 실패:', 'color: orange;', mutedError.message);
                                        }});
                                    }});
                            }} else {{
                                console.log('⚠️ 오래된 브라우저 - play() 직접 호출');
                                audio.play();
                            }}
                        }}
                    }}, 100);
                </script>
            """, unsafe_allow_html=True)
            
            return True
    
    return False

# 메시지 표시 함수 (모든 메시지 왼쪽, 홀수번째 노란색)
def display_message(name, message_text, image_path, time_str, index):
    """모든 메시지를 왼쪽에 표시, 홀수 번째는 노란색 배경"""
    
    # 이미지 HTML 생성
    image_html = ""
    if image_path and os.path.exists(image_path):
        with open(image_path, 'rb') as img_file:
            img_data = base64.b64encode(img_file.read()).decode()
            ext = os.path.splitext(image_path)[1].lower()
            mime_type = "image/jpeg" if ext in [".jpg", ".jpeg"] else "image/png"
            image_html = f'<img src="data:{mime_type};base64,{img_data}">'
    else:
        image_html = '<div style="width: 100%; height: 100%; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); display: flex; align-items: center; justify-content: center; color: white; font-weight: bold;">👤</div>'
    
    # 홀수(1, 3, 5...)는 노란색, 짝수(0, 2, 4...)는 회색
    is_yellow = (index % 2 == 1)
    bubble_class = "message-bubble-yellow" if is_yellow else "message-bubble-left"
    
    # 줄바꿈 처리: \n을 <br>로 변환
    formatted_message = message_text.replace('\n', '<br>') if message_text else '(메시지 없음)'
    
    # 모든 메시지를 왼쪽에 표시 (고유 ID 부여)
    st.markdown(f"""
        <div class="message-wrapper" id="message-{index}">
            <div class="message-container-left">
                <div class="profile-image">{image_html}</div>
                <div class="message-content message-content-left">
                    <div class="user-name">{name}</div>
                    <div class="{bubble_class}">
                        <div class="message-text">{formatted_message}</div>
                    </div>
                    <div class="message-time">{time_str}</div>
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)

# 강력한 자동 스크롤 함수
def auto_scroll_to_bottom():
    """st.markdown을 사용한 강력한 자동 스크롤"""
    st.markdown("""
    <script>
        window.scrollTo({
            top: document.documentElement.scrollHeight,
            behavior: 'smooth'
        });
        
        // 여러 번 실행해서 확실히 하기
        setTimeout(() => {
            window.scrollTo({
                top: document.documentElement.scrollHeight,
                behavior: 'smooth'
            });
        }, 500);
        
        setTimeout(() => {
            window.scrollTo({
                top: document.documentElement.scrollHeight,
                behavior: 'smooth'
            });
        }, 1000);
    </script>
    """, unsafe_allow_html=True)

# ============ 메인 콘텐츠 ============

# 환영 제목
st.markdown("""
    <div class="welcome-message">
        이우용 책임님<br>
        🎉 자산운영팀에 오신 것을 환영합니다! 🎉
    </div>
    <div class="welcome-subtitle">
        팀원들의 따뜻한 환영 메시지를 확인해보세요
""", unsafe_allow_html=True)

# 메시지 표시 영역 시작
st.markdown('<div class="messages-area">', unsafe_allow_html=True)

# Auto Play 시작 버튼 또는 메시지 표시
if not st.session_state.auto_play_started:
    # 시작 전: 중간 버튼 표시
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("🎬 시작하기", use_container_width=True, key="start_button"):
            # Auto Play 시작
            json_messages = load_messages_from_json()
            
            if json_messages:
                st.session_state.auto_play_started = True
                st.session_state.auto_play_messages = json_messages
                st.session_state.auto_play_index = 0
                st.session_state.music_playing = True  # 여기서 True로 설정
                
                # 음악 재생 시도 (버튼 클릭 직후에 재생)
                if play_welcome_music():
                    st.info("🎵 음악이 재생 중입니다. (welcome_music.mp3, .wav, .ogg, .m4a)")
                else:
                    st.info("ℹ️ 음악 파일을 찾을 수 없습니다. (welcome_music.mp3, .wav, .ogg, .m4a)")
                
                st.rerun()
            else:
                st.error("❌ JSON 파일에서 메시지를 읽을 수 없습니다.")
                st.info("📋 messages_new.json 파일을 확인해주세요.\n- name: 이름 (필수)\n- message: 메시지 (선택사항)\n- image_path: 이미지 경로 (선택사항)")

else:
    # Auto Play 진행 중 (음악은 이미 재생 중)
    if st.session_state.auto_play_index < len(st.session_state.auto_play_messages):
        # 메시지들 표시
        for idx in range(st.session_state.auto_play_index + 1):
            msg = st.session_state.auto_play_messages[idx]
            display_message(
                msg['name'],
                msg['message'],
                msg['image_path'],
                msg['timestamp'],
                idx  # 인덱스 전달
            )
        
        # 자동 스크롤 실행
        auto_scroll_to_bottom()
        
        # 다음 메시지 자동 재생
        if st.session_state.auto_play_index < len(st.session_state.auto_play_messages) - 1:
            st.session_state.auto_play_index += 1
            time.sleep(5)  # 메시지 표시 간격 (5초)
            st.rerun()
    
    else:
        # 모든 메시지 표시 완료 → 축하 애니메이션
        for idx, msg in enumerate(st.session_state.auto_play_messages):
            display_message(
                msg['name'],
                msg['message'],
                msg['image_path'],
                msg['timestamp'],
                idx  # 인덱스 전달
            )
        
        st.markdown("""
            <div class="celebration-message">
            <span style="font-size: 24px; margin-top: 20px;">축하합니다! ✨</span>
            </div>
        """, unsafe_allow_html=True)
        
        # 자동 스크롤 실행
        auto_scroll_to_bottom()
        
        # 축하 이펙트
        col1, col2, col3 = st.columns(3)
        with col2:
            st.balloons()
