import streamlit as st
import time
from datetime import datetime
import random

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
            margin-bottom: 30px;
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
            font-size: 40px;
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

# Default character emojis
DEFAULT_CHARACTERS = {
    "복주머니 고양이": "😸",
    "행운 고양이": "🐱",
    "금색 고양이": "🐈",
    "하트 고양이": "😻",
    "팀원 대표": "👥",
    "팀 마스코트": "🐾"
}

# Sample welcome messages
SAMPLE_MESSAGES = [
    "환영합니다! 팀에 함께하게 되어 정말 기쁩니다! 🎉",
    "새로운 팀원을 환영합니다! 앞으로 함께 멋진 것들을 만들어요! ✨",
    "환영 축하합니다! 저희 팀의 일원이 되어주셔서 감사합니다! 💪",
    "우리 팀에 오신 것을 환영합니다! 화이팅! 🚀",
    "환영합니다! 함께 성장할 수 있어서 기쁩니다! 🌟",
    "팀에 오신 것을 진심으로 환영합니다! 함께 화이팅해요! 💖",
]

SAMPLE_NAMES = [
    "김선영 매니저",
    "박주은 팀장",
    "이재현 개발자",
    "최민지 디자이너",
    "손준호 PM",
    "정수현 QA",
]

# 메시지 표시 함수
def display_message(name, character, message_text, time_str):
    emoji = DEFAULT_CHARACTERS.get(character, "😸")
    st.markdown(f"""
        <div class="message-container">
            <div class="profile-image">{emoji}</div>
            <div class="message-content">
                <div class="user-name">{name} ({character})</div>
                <div class="message-text">{message_text}</div>
                <div class="message-time">{time_str}</div>
            </div>
        </div>
    """, unsafe_allow_html=True)

# ============ 메인 콘텐츠 ============

# 환영 제목
st.markdown("""
    <div class="welcome-message">
            <span style="color: #1E3C72;">이우용 책임님<br>   
            🎉 자산운영팀에 오신 것을 진심으로 환영합니다! 🎉
    </div>
    <div class="welcome-subtitle">
        팀원들의 따뜻한 환영 메시지를 확인해보세요
    </div>
""", unsafe_allow_html=True)

# 메시지 표시 영역 시작
st.markdown('<div class="messages-area">', unsafe_allow_html=True)

# 메시지 표시
if st.session_state.messages:
    for msg in st.session_state.messages:
        display_message(
            msg['name'],
            msg['character'],
            msg['message'],
            msg['timestamp']
        )
else:
    st.markdown("""
        <div class="empty-state">
            <h3>📭 아직 환영 메시지가 없습니다</h3>
            <p>아래 입력창에서 환영 메시지를 추가해보세요!</p>
        </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# ============ 하단 입력 영역 (고정) ============

st.markdown('<div class="bottom-input">', unsafe_allow_html=True)

st.markdown("**📝 메시지 입력**")

# 입력 폼
col_profile, col_form, col_send = st.columns([0.8, 4, 0.8])

# 프로필 미리보기 (왼쪽)
with col_profile:
    selected_character = st.selectbox(
        "프로필 선택",
        list(DEFAULT_CHARACTERS.keys()),
        key="character_select",
        label_visibility="collapsed"
    )
    
    emoji = DEFAULT_CHARACTERS.get(selected_character, "😸")
    st.markdown(f"""
        <div class="profile-preview">
            {emoji}
        </div>
    """, unsafe_allow_html=True)

# 중앙 입력 폼
with col_form:
    # 이름 입력
    input_name = st.text_input(
        "이름",
        value=st.session_state.input_name,
        placeholder="이름을 입력하세요",
        label_visibility="collapsed",
        key="name_input"
    )
    
    # 메시지 입력
    chat_input = st.text_area(
        "메시지",
        placeholder="환영 메시지를 작성해주세요...",
        height=60,
        label_visibility="collapsed",
        key="message_input"
    )

# 전송 버튼 (오른쪽)
with col_send:
    st.markdown("<div style='margin-top: 5px;'></div>", unsafe_allow_html=True)
    
    if st.button("📤 전송", use_container_width=True, key="send_btn"):
        if input_name.strip() and chat_input.strip():
            new_message = {
                "name": input_name.strip(),
                "character": selected_character,
                "message": chat_input.strip(),
                "timestamp": datetime.now().strftime("%H:%M:%S"),
            }
            st.session_state.messages.append(new_message)
            
            # 입력창 초기화
            st.session_state.input_name = ""
            
            # 환영 메시지면 폭죽 이펙트
            if "환영" in chat_input:
                st.snow()
            
            st.rerun()
        elif not input_name.strip():
            st.error("⚠️ 이름을 입력해주세요!")
        elif not chat_input.strip():
            st.error("⚠️ 메시지를 입력해주세요!")

st.markdown('</div>', unsafe_allow_html=True)

# ============ 메뉴 버튼들 (위쪽에 배치) ============

st.markdown("---")
st.markdown("### 📝 메시지 관리")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("➕ 샘플 메시지 추가", use_container_width=True):
        new_message = {
            "name": random.choice(SAMPLE_NAMES),
            "character": random.choice(list(DEFAULT_CHARACTERS.keys())),
            "message": random.choice(SAMPLE_MESSAGES),
            "timestamp": datetime.now().strftime("%H:%M:%S"),
        }
        st.session_state.messages.append(new_message)
        st.rerun()

with col2:
    if st.button("🎲 랜덤 생성", use_container_width=True):
        characters = list(DEFAULT_CHARACTERS.keys())
        selected_char = random.choice(characters)
        new_message = {
            "name": random.choice(SAMPLE_NAMES),
            "character": selected_char,
            "message": random.choice(SAMPLE_MESSAGES),
            "timestamp": datetime.now().strftime("%H:%M:%S"),
        }
        st.session_state.messages.append(new_message)
        st.rerun()

with col3:
    if st.button("🗑️ 모든 메시지 삭제", use_container_width=True):
        if st.session_state.messages:
            st.session_state.messages = []
            st.success("모든 메시지가 삭제되었습니다!")
            st.rerun()

st.markdown("---")
st.markdown(f"📊 **총 {len(st.session_state.messages)}개**의 환영 메시지")

st.markdown("""
    <div style='text-align: center; color: #999; padding: 20px; margin-top: 20px;'>
        <p>✨ Welcome Rolling Paper v1.0 ✨</p>
        <p style='font-size: 12px;'>팀의 따뜻한 환영으로 시작하는 새로운 여정을 응원합니다!</p>
    </div>
""", unsafe_allow_html=True)
