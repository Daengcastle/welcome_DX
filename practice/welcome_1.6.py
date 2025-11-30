import streamlit as st
import time
from datetime import datetime
import random
import json
import os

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
        
        /* 메인 컨테이너 */
        .main {
            max-width: 900px;
            margin: 0 auto;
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
        
        /* 메시지 전체 컨테이너 - 중앙 정렬 */
        .message-wrapper {
            display: flex;
            width: 100%;
            margin-bottom: 16px;
            padding: 0;
            box-sizing: border-box;
            animation: slideUp 0.5s ease-in-out;
        }
        
        /* 메시지 컨테이너 - 왼쪽 (상대방) */
        .message-container-left {
            display: flex;
            gap: 12px;
            width: 100%;
            padding: 0 20px;
            align-items: flex-start;
            justify-content: flex-start;
        }
        
        /* 메시지 컨테이너 - 오른쪽 (나) */
        .message-container-right {
            display: flex;
            flex-direction: row-reverse;
            gap: 12px;
            width: 100%;
            padding: 0 20px;
            align-items: flex-start;
            justify-content: flex-end;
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
        
        /* 메시지 내용 */
        .message-content {
            flex: 0 1 auto;
            max-width: 85%;
            display: flex;
            flex-direction: column;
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
        
        /* 메시지 말풍선 - 오른쪽 */
        .message-bubble-right {
            background-color: #c8f7dc;
            color: #333;
            padding: 10px 14px;
            border-radius: 12px;
            word-break: break-word;
            display: inline-block;
            width: fit-content;
            margin-right: auto;
        }
        
        /* 사용자 이름 */
        .user-name {
            font-weight: bold;
            color: #333;
            margin-bottom: 4px;
            font-size: 13px;
        }
        
        /* 메시지 텍스트 */
        .message-text {
            line-height: 1.4;
            font-size: 15px;
        }
        
        /* 시간 스탬프 */
        .message-time {
            color: #999;
            font-size: 11px;
            margin-top: 4px;
            text-align: right;
        }
        
        /* 메시지 영역에 여백 */
        .messages-area {
            padding-bottom: 50px;
            min-height: auto;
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

# JSON 파일에서 메시지 로드 함수
@st.cache_data
def load_messages_from_json():
    """messages.json에서 메시지 읽어오기"""
    try:
        file_path = "messages.json"
        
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

# 메시지 표시 함수 (좌우 번갈아가기)
def display_message(name, message_text, image_path, time_str, index):
    """좌우 번갈아가며 메시지 표시"""
    
    # 이미지 HTML 생성
    image_html = ""
    if image_path and os.path.exists(image_path):
        with open(image_path, 'rb') as img_file:
            import base64
            img_data = base64.b64encode(img_file.read()).decode()
            ext = os.path.splitext(image_path)[1].lower()
            mime_type = "image/jpeg" if ext in [".jpg", ".jpeg"] else "image/png"
            image_html = f'<img src="data:{mime_type};base64,{img_data}">'
    else:
        image_html = '<div style="width: 100%; height: 100%; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); display: flex; align-items: center; justify-content: center; color: white; font-weight: bold;">👤</div>'
    
    # 홀수(0, 2, 4...)는 왼쪽, 짝수(1, 3, 5...)는 오른쪽
    is_right = (index % 2 == 1)
    
    if is_right:
        # 오른쪽 메시지 (연두색)
        st.markdown(f"""
            <div class="message-wrapper">
                <div class="message-container-right">
                    <div class="message-content">
                        <div class="message-bubble-right">
                            <div class="message-text">{message_text if message_text else '(메시지 없음)'}</div>
                        </div>
                        <div class="message-time">{time_str}</div>
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)
    else:
        # 왼쪽 메시지 (회색)
        st.markdown(f"""
            <div class="message-wrapper">
                <div class="message-container-left">
                    <div class="profile-image">{image_html}</div>
                    <div class="message-content">
                        <div class="user-name">{name}</div>
                        <div class="message-bubble-left">
                            <div class="message-text">{message_text if message_text else '(메시지 없음)'}</div>
                        </div>
                        <div class="message-time">{time_str}</div>
                    </div>
                </div>
            </div>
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
                st.rerun()
            else:
                st.error("❌ JSON 파일에서 메시지를 읽을 수 없습니다.")
                st.info("📋 messages.json 파일을 확인해주세요.\n- name: 이름 (필수)\n- message: 메시지 (선택사항)\n- image_path: 이미지 경로 (선택사항)")

else:
    # Auto Play 진행 중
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
        
        # 다음 메시지 자동 재생
        if st.session_state.auto_play_index < len(st.session_state.auto_play_messages) - 1:
            st.session_state.auto_play_index += 1
            time.sleep(1)  # 메시지 표시 간격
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
        
        # 축하 이펙트
        col1, col2, col3 = st.columns(3)
        with col2:
            st.balloons()


st.markdown("""
    <div style='text-align: center; color: #999; padding: 10px; margin-top: 20px;'>
        <p>✨ Welcome Rolling Paper v1.0 ✨</p>
        <p style='font-size: 12px;'>팀의 따뜻한 환영으로 시작하는 새로운 여정을 응원합니다!</p>
    </div>
""", unsafe_allow_html=True)
