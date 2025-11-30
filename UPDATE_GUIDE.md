# Welcome Rolling Paper 업데이트 가이드

## 📝 변경사항

### 1. **메시지 표시 방식 변경**
- **이전**: 모든 메시지가 페이지에 쌓여서 계속 아래로 달리는 형식
- **현재**: 한 메시지씩 표시 → 3초 유지 → 사라짐 → 다음 메시지 표시
  - 각 메시지가 명확하게 돋보입니다
  - 시청자가 각 메시지에 집중할 수 있습니다

### 2. **음악 버튼 추가**
- 오른쪽 상단에 고정된 🎵 버튼
- 클릭하면 지정된 음악(welcome_music.mp3/wav/ogg/m4a)이 재생됩니다
- 아무 시간에나 음악을 재생할 수 있습니다

### 3. **완료 후 이미지 표시**
- 모든 메시지가 표시된 후 자동으로 JSON에서 읽은 제목과 함께 이미지 표시
- 이미지는 중앙에 배치되며 제목이 위에 표시됩니다
- 축하 풍선 이펙트가 나타납니다

---

## 📂 파일 구조

```
project/
├── welcome_updated.py          # ✨ 수정된 메인 파일
├── messages_new.json           # 메시지 데이터
├── welcome_music.mp3           # 음악 파일 (선택사항)
├── profile1.jpg                # 프로필 사진들
├── profile2.jpg
├── profile3.jpg
├── profile4.jpg
└── completion_image.jpg        # 완료 후 표시할 이미지
```

---

## 🔧 messages_new.json 형식

### 기본 구조
```json
{
  "messages": [
    {
      "name": "이름",
      "message": "메시지 내용",
      "image_path": "프로필_이미지_경로"
    }
  ],
  "completion": {
    "title": "완료 화면 제목",
    "image_path": "완료_이미지_경로"
  }
}
```

### 상세 설명

#### messages 배열
- `name` (필수): 메시지 작성자의 이름
- `message` (선택): 메시지 내용
  - 줄바꿈이 필요하면 `\n` 사용 (예: `"안녕하세요\n환영합니다"`)
  - 빈 문자열이어도 됨: `"message": ""`
- `image_path` (선택): 프로필 이미지 경로
  - 지원 형식: JPG, JPEG, PNG
  - 없으면 기본 그라데이션 배경 표시

#### completion 객체
- `title` (필수): 완료 화면에 표시될 제목
- `image_path` (필수): 완료 화면에 표시될 이미지 경로
  - 모든 메시지가 끝난 후 표시됨

---

## 📋 사용 예시

### 예제 1: 기본 사용
```json
{
  "messages": [
    {
      "name": "김영희",
      "message": "환영합니다!",
      "image_path": "kim.jpg"
    },
    {
      "name": "이철수",
      "message": "함께 열심히 일해요!",
      "image_path": "lee.jpg"
    }
  ],
  "completion": {
    "title": "Welcome! 🎉",
    "image_path": "welcome.jpg"
  }
}
```

### 예제 2: 프로필 이미지 없이
```json
{
  "messages": [
    {
      "name": "홍길동",
      "message": "메시지입니다"
    }
  ],
  "completion": {
    "title": "축하합니다!",
    "image_path": "finish.png"
  }
}
```

### 예제 3: 여러 줄 메시지
```json
{
  "messages": [
    {
      "name": "박민지",
      "message": "첫 번째 줄\n두 번째 줄\n세 번째 줄",
      "image_path": "park.jpg"
    }
  ],
  "completion": {
    "title": "화이팅!",
    "image_path": "cheer.jpg"
  }
}
```

---

## 🎵 음악 파일

### 지원 형식
- `welcome_music.mp3` ⭐ (권장)
- `welcome_music.wav`
- `welcome_music.ogg`
- `welcome_music.m4a`

### 파일 배치
프로젝트 루트 디렉토리에 음악 파일을 놓으세요:
```
C:/Users/WIA/Welcome_DX/
├── welcome_updated.py
├── welcome_music.mp3  ← 여기에 배치
└── messages_new.json
```

### 음악 재생 방법
1. 오른쪽 상단 🎵 버튼을 클릭하면 언제든 재생
2. 시작하기 버튼을 누르면 자동으로 음악 재생 시작

---

## 🚀 실행 방법

### 방법 1: 기존 파일명 유지
```bash
# 기존 파일을 백업하고
cp welcome_2.2.py welcome_2.2.py.backup

# welcome_updated.py의 내용을 welcome_2.2.py에 복사
```

### 방법 2: 새 파일로 실행
```bash
streamlit run welcome_updated.py
```

---

## ⏱️ 메시지 표시 시간

- **메시지 표시 지속 시간**: 3초
- **음악**: 음악 파일의 길이만큼 재생

필요시 코드에서 `time.sleep(3)` 부분을 수정하여 시간 조정 가능:
- 1초 표시: `time.sleep(1)`
- 5초 표시: `time.sleep(5)`

---

## 🎨 색상 커스터마이징

### 메시지 말풍선 색상
**파일에서 CSS 스타일 수정:**

```css
/* 짝수 메시지 (회색) */
.message-bubble-left {
    background-color: #f0f0f0;  /* 여기 수정 */
}

/* 홀수 메시지 (노란색) */
.message-bubble-yellow {
    background-color: #fffacd;  /* 여기 수정 */
}
```

### 음악 버튼 색상
```css
.music-button {
    background-color: #667eea;  /* 일반 상태 */
    /* 호버 시: #764ba2 */
}
```

---

## ⚠️ 주의사항

1. **경로 확인**: 이미지 경로는 상대 경로 또는 절대 경로 모두 사용 가능
2. **JSON 유효성**: 따옴표, 쉼표 등을 정확히 작성해야 함
3. **한글 인코딩**: `messages_new.json` 파일을 UTF-8로 저장
4. **파일 없음**: 이미지/음악 파일이 없으면 기본값으로 표시되거나 오류 표시

---

## 📞 문제 해결

### 메시지가 안 보임
- `messages_new.json` 파일 존재 확인
- JSON 형식 유효성 확인 (VS Code 사용 권장)
- `name` 필드가 비어있지 않은지 확인

### 음악이 재생 안 됨
- `welcome_music.mp3` 파일이 프로젝트 루트에 있는지 확인
- 브라우저 볼륨 확인
- 다른 음악 형식 시도 (mp3 → wav → ogg)

### 이미지가 안 보임
- 이미지 경로가 정확한지 확인
- 파일 확장자 확인 (jpg, jpeg, png만 지원)
- 파일이 프로젝트 디렉토리에 있는지 확인

### 메시지 순서 이상
- `messages_new.json`의 배열 순서 확인
- JSON 유효성 검사

---

## 💡 팁

1. **프리뷰**: JSON 파일을 먼저 온라인 JSON 유효성 검사기로 확인
2. **이미지**: 프로필 사진은 정사각형(1:1)이 가장 좋음
3. **음악**: MP3 형식이 가장 호환성이 좋음
4. **메시지**: 너무 길면 여러 줄로 나누기 (`\n` 사용)

---

## 📊 예상 흐름도

```
1. 페이지 로드
   ↓
2. "🎬 시작하기" 버튼 클릭
   ↓
3. 음악 자동 재생 시작
   ↓
4. 메시지 1 표시 (3초) → 사라짐
   ↓
5. 메시지 2 표시 (3초) → 사라짐
   ↓
... (반복)
   ↓
N. 마지막 메시지 표시 (3초) → 사라짐
   ↓
N+1. 완료 이미지 + 제목 표시
   ↓
N+2. 풍선 이펙트 🎈
```

---

**수정 완료! 즐거운 환영식 되세요! 🎉**
