import streamlit as st
import time
from datetime import datetime
import random
import json
import os
from PIL import Image

# Page configuration
st.set_page_config(
    page_title="Welcome Rolling Paper",
    page_icon="🎉",
    layout="wide",
    initial_sidebar_state="collapsed"  # ✅ 왼쪽 바 제거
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
            color: #000000;  /* ✅ 검은색 */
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
        
        /* 메시지 컨테이너 */
        .message-container {
            display: flex;
            gap: 15px;
            margin-bottom: 20px;
            padding: 15px;
            background-color: #f8f9fa;
            border-radius: 8px;
            align-items: flex-start;
            animation: slideUp 0.5s ease-in-out;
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
            width: 50px;
            height: 50px;
            min-width: 50px;
            border-radius: 50%;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: bold;
            font-size: 28px;
            color: white;
            border: 3px solid white;
            overflow: hidden;
        }
        
        .profile-image img {
            width: 100%;
            height: 100%;
            object-fit: cover;
        }
        
        /* 메시지 내용 */
        .message-content {
            flex: 1;
        }
        
        /* 사용자 이름 */
        .user-name {
            font-weight: bold;
            color: #333;
            margin-bottom: 5px;
            font-size: 15px;
        }
        
        /* 메시지 텍스트 */
        .message-text {
            color: #555;
            line-height: 1.5;
            font-size: 14px;
        }
        
        /* 시간 스탬프 */
        .message-time {
            color: #999;
            font-size: 12px;
            margin-top: 8px;
        }
        
        /* 빈 상태 */
        .empty-state {
            text-align: center;
            padding: 60px 20px;
            color: #999;
        }
        
        /* 시작 버튼 컨테이너 */
        .start-button-container {
            text-align: center;
            padding: 60px 20px;
        }
        
        /* 메시지 영역에 여백 추가 (입력창 고정용) */
        .messages-area {
            padding-bottom: 50px;
            min-height: auto;
        }
        
        /* 하단 입력창 */
        .bottom-input {
            position: fixed;
            bottom: 0;
            left: 0;
            right: 0;
            background-color: white;
            padding: 15px;
            border-top: 1px solid #e0e0e0;
            z-index: 1000;
            box-shadow: 0 -2px 10px rgba(0,0,0,0.1);
            max-width: 100%;
        }
        
        /* 입력 영역 컨테이너 */
        .input-form-container {
            background: white;
            padding: 15px;
            border-radius: 8px;
        }
        
        /* 프로필 미리보기 */
        .profile-preview {
            width: 60px;
            height: 60px;
            min-width: 60px;
            border-radius: 50%;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: bold;
            font-size: 32px;
            color: white;
            border: 3px solid #667eea;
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
        
        /* 텍스트 입력 */
        .stTextInput > div > div > input {
            padding: 10px 15px;
            font-size: 14px;
        }
        
        /* 선택 상자 */
        .stSelectbox > div > div > select {
            padding: 10px 15px;
            font-size: 14px;
        }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'input_name' not in st.session_state:
    st.session_state.input_name = ""
if 'input_character' not in st.session_state:
    st.session_state.input_character = "복주머니 고양이"
if 'auto_play_started' not in st.session_state:
    st.session_state.auto_play_started = False
if 'auto_play_index' not in st.session_state:
    st.session_state.auto_play_index = 0
if 'auto_play_messages' not in st.session_state:
    st.session_state.auto_play_messages = []

# Default character emojis
DEFAULT_CHARACTERS = {
    "복주머니 고양이": "😸",
    "행운 고양이": "🐱",
    "금색 고양이": "🐈",
    "하트 고양이": "😻",
    "팀원 대표": "👥",
    "팀 마스코트": "🐾"
}

# JSON 파일에서 메시지 로드 함수
@st.cache_data
def load_messages_from_json():
    """messages.json에서 메시지 읽어오기"""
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

# 메시지 표시 함수 (이미지 포함)
def display_message(name, message_text, image_path, time_str):
    """이미지를 포함한 메시지 표시"""
    
    # 이미지 경로 확인
    image_html = ""
    if image_path and os.path.exists(image_path):
        # 이미지 파일이 존재하는 경우 - base64로 인코딩
        with open(image_path, 'rb') as img_file:
            import base64
            img_data = base64.b64encode(img_file.read()).decode()
            # 파일 확장자 확인
            ext = os.path.splitext(image_path)[1].lower()
            mime_type = "image/jpeg" if ext in [".jpg", ".jpeg"] else "image/png"
            image_html = f'<img src="data:{mime_type};base64,{img_data}" style="width: 100%; height: 100%; object-fit: cover;">'
    else:
        # 이미지가 없으면 기본 색상 배경
        image_html = '<div style="width: 100%; height: 100%; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); display: flex; align-items: center; justify-content: center; color: white; font-weight: bold; font-size: 24px;">👤</div>'
    
    st.markdown(f"""
        <div class="message-container">
            <div class="profile-image">
                {image_html}
            </div>
            <div class="message-content">
                <div class="user-name">{name}</div>
                <div class="message-text">{message_text}</div>
                <div class="message-time">{time_str}</div>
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
                msg['timestamp']
            )
        
        # 다음 메시지 자동 재생
        if st.session_state.auto_play_index < len(st.session_state.auto_play_messages) - 1:
            st.session_state.auto_play_index += 1
            time.sleep(1)  # 메시지 표시 간격
            st.rerun()
    
    else:
        # 모든 메시지 표시 완료 → 축하 애니메이션
        for msg in st.session_state.auto_play_messages:
            display_message(
                msg['name'],
                msg['message'],
                msg['image_path'],
                msg['timestamp']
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
