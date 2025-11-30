import streamlit as st
import json
import os
import base64
from datetime import datetime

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
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
        }
        
        /* 환영 메시지 제목 */
        .welcome-message {
            font-size: 32px;
            font-weight: bold;
            color: #000000;
            margin: 30px 0 10px 0;
            text-align: center;
        }
        
        .welcome-subtitle {
            text-align: center;
            color: #666;
            font-size: 16px;
            margin-bottom: 30px;
        }
        
        /* 채팅방 카드 */
        .chat-room-card {
            background: white;
            border: 1px solid #e0e0e0;
            border-radius: 12px;
            padding: 15px;
            cursor: pointer;
            transition: all 0.3s ease;
            display: flex;
            flex-direction: column;
            align-items: center;
            text-align: center;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
            user-select: none;
        }
        
        .chat-room-card:hover {
            box-shadow: 0 4px 15px rgba(0,0,0,0.15);
            transform: translateY(-2px);
            border-color: #667eea;
        }
        
        .chat-room-card:active {
            transform: scale(0.98);
        }
        
        /* 프로필 사진 */
        .profile-image-large {
            width: 120px;
            height: 120px;
            border-radius: 50%;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: bold;
            font-size: 48px;
            color: white;
            border: 3px solid white;
            overflow: hidden;
            margin-bottom: 12px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.15);
            flex-shrink: 0;
        }
        
        .profile-image-large img {
            width: 100%;
            height: 100%;
            object-fit: cover;
        }
        
        /* 팀원 이름 */
        .member-name {
            font-size: 18px;
            font-weight: bold;
            color: #333;
            margin-bottom: 8px;
        }
        
        /* 메시지 미리보기 */
        .message-preview {
            font-size: 13px;
            color: #666;
            overflow: hidden;
            text-overflow: ellipsis;
            white-space: nowrap;
            width: 100%;
        }
        
        /* 메시지 상세 뷰 */
        .message-detail-container {
            max-width: 700px;
            margin: 20px auto;
        }
        
        .message-detail-header {
            display: flex;
            align-items: center;
            gap: 15px;
            margin-bottom: 20px;
            padding-bottom: 15px;
            border-bottom: 2px solid #f0f0f0;
        }
        
        .message-detail-profile {
            width: 80px;
            height: 80px;
            border-radius: 50%;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: bold;
            font-size: 36px;
            color: white;
            overflow: hidden;
            flex-shrink: 0;
        }
        
        .message-detail-profile img {
            width: 100%;
            height: 100%;
            object-fit: cover;
        }
        
        .message-detail-info h2 {
            margin: 0;
            color: #333;
            font-size: 24px;
        }
        
        .message-detail-info p {
            margin: 0;
            color: #999;
            font-size: 12px;
        }
        
        /* 메시지 본문 */
        .message-body {
            background: #FFFACD;
            padding: 20px;
            border-radius: 8px;
            line-height: 1.8;
            color: #333;
            font-size: 20px;
            white-space: normal;
            word-break: break-word;
            text-indent: 0;
            margin: 0;  ← 이 줄 추가
             
        }
        
        /* 최종 축하 섹션 */
        .final-celebration {
            background: #1E3A8A;
            border-radius: 20px;
            padding: 40px;
            margin: 40px auto;
            max-width: 600px;
            text-align: center;
            color: white;
            box-shadow: 0 10px 30px rgba(0,0,0,0.3);
        }
        
        .final-celebration h1 {
            font-size: 48px;
            margin-bottom: 20px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }
        
        .final-celebration p {
            font-size: 22px;
            margin-bottom: 15px;
            line-height: 1.6;
        }
        
        .celebration-image {
            border-radius: 15px;
            box-shadow: 0 8px 25px rgba(0,0,0,0.2);
            margin: 30px 0;
            max-width: 100%;
        }
        
        .fireworks {
            font-size: 60px;
            margin: 20px 0;
        }
        
        /* 버튼 여백 조절 */
        button {
            margin-top: -10px !important;
            margin-bottom: 0 !important;
        }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'selected_member' not in st.session_state:
    st.session_state.selected_member = None
if 'all_members' not in st.session_state:
    st.session_state.all_members = []

# JSON 파일에서 메시지 로드 함수
@st.cache_data(show_spinner=False)
def load_messages_from_json():
    """messages_new.json에서 메시지 읽어오기"""
    try:
        file_path = "messages_new.json"
        
        if not os.path.exists(file_path):
            st.warning(f"⚠️ {file_path} 파일을 찾을 수 없습니다.")
            return []
        
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        members = []
        for item in data:
            name = item.get("name", "").strip()
            message = item.get("message", "").strip()
            image_path = item.get("image_path", "").strip()
            
            if name:
                members.append({
                    "name": name,
                    "message": message,
                    "image_path": image_path,
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                })
        
        return members
    
    except Exception as e:
        st.error(f"❌ 파일 읽기 오류: {str(e)}")
        return []

# 이미지를 HTML 형식으로 변환
def get_image_html(image_path):
    """이미지를 base64로 인코딩하여 HTML로 반환"""
    if image_path and os.path.exists(image_path):
        try:
            with open(image_path, 'rb') as img_file:
                img_data = base64.b64encode(img_file.read()).decode()
                ext = os.path.splitext(image_path)[1].lower()
                mime_type = "image/jpeg" if ext in [".jpg", ".jpeg"] else "image/png"
                return f'<img src="data:{mime_type};base64,{img_data}">'
        except:
            return '<div style="width: 100%; height: 100%; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); display: flex; align-items: center; justify-content: center; color: white; font-weight: bold;">👤</div>'
    else:
        return '<div style="width: 100%; height: 100%; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); display: flex; align-items: center; justify-content: center; color: white; font-weight: bold;">👤</div>'

# 메시지 미리보기 텍스트 (한 줄만)
def get_preview_text(message, max_length=30):
    """메시지 미리보기 (한 줄, 최대 길이 제한)"""
    if not message:
        return "(메시지 없음)"
    # 줄바꿈 제거
    preview = message.split('\n')[0].strip()
    if len(preview) > max_length:
        return preview[:max_length] + "..."
    return preview

# 채팅방 카드 표시
def display_chat_room_card(member, index):
    """채팅방 카드를 표시"""
    image_html = get_image_html(member['image_path'])
    preview_text = get_preview_text(member['message'])
    
    st.markdown(f"""
    <div class="chat-room-card">
        <div class="profile-image-large">{image_html}</div>
        <div class="member-name">{member['name']}</div>
        <div class="message-preview">💬 {preview_text}</div>
    </div>
    """, unsafe_allow_html=True)

# 메시지 상세 뷰
def display_message_detail(member):
    """메시지 상세 뷰 표시"""
    image_html = get_image_html(member['image_path'])
    formatted_message = member['message'].strip().replace('\n', '<br>') if member['message'] else "(메시지 없음)"
    
    st.markdown(f"""
    <div class="message-detail-container">
        <div class="message-detail-header">
            <div class="message-detail-profile">{image_html}</div>
            <div class="message-detail-info">
                <h2>{member['name']}</h2>
                <p>{member['timestamp']}</p>
            </div>
        </div>
        <div class="message-body">
            {formatted_message}
        </div>
    </div>
    """, unsafe_allow_html=True)

# 최종 축하 화면
def display_final_celebration():
    
    st.markdown(f"""
    <div class="final-celebration">
        <h1>&nbsp;&nbsp;🎉 환영합니다 ! 🎉</h1>
        <p><strong>이우용 책임님</strong></p>
        <p>자산운영팀 모두가 따뜻하게 맞이해드리는</p>
        <p>그 마음이 전달되었기를 바랍니다.</p>
        <br>
        <p style="font-size: 18px; font-style: italic;">'새로운 시작을 다시 한 번 축하드립니다!'</p>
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
        팀원들의 따뜻한 환영 메시지를 확인해보세요 (버튼을 클릭하여 열기)
    </div>
""", unsafe_allow_html=True)

# 음악 플레이어 - 모든 페이지에서 계속 재생
if os.path.exists('welcome_music.wav'):
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("<div style='text-align: center; margin: 20px 0;'>", unsafe_allow_html=True)
        audio_file = open('welcome_music.wav', 'rb')
        audio_bytes = audio_file.read()
        st.audio(audio_bytes, format='audio/wav', loop=True)
        st.markdown("</div>", unsafe_allow_html=True)

# 멤버 데이터 로드
if not st.session_state.all_members:
    st.session_state.all_members = load_messages_from_json()

members = st.session_state.all_members

if not members:
    st.error("❌ 메시지를 불러올 수 없습니다. messages_new.json 파일을 확인해주세요.")
else:
    # 메시지 상세 뷰가 선택되었을 때
    if st.session_state.selected_member is not None:
        col1, col2, col3 = st.columns([1, 2, 1])
        with col1:
            if st.button("◀ 목록으로", key="back_button"):
                st.session_state.selected_member = None
                st.rerun()
        
        st.markdown("<div style='margin-top: 0px;'></div>", unsafe_allow_html=True)
        display_message_detail(members[st.session_state.selected_member])
    else:
        # 채팅방 목록 뷰
        num_cols = 4
        cols = st.columns(num_cols)
        
        for idx, member in enumerate(members):
            col_idx = idx % num_cols
            with cols[col_idx]:
                display_chat_room_card(member, idx)
                st.markdown("<div style='height: 15px;'></div>", unsafe_allow_html=True)  # ← 여백 추가
                # 버튼으로 메시지 열기
                if st.button(f"💬 메시지 보기", key=f"member-{idx}"):
                    st.session_state.selected_member = idx
                    st.rerun()
        
        # 모든 메시지 확인 후 축하 메시지
        st.markdown("<br><br>", unsafe_allow_html=True)
        display_final_celebration()
