# HTML Image Downloader & Parser 🖼️

HTML 문서 내의 이미지(`<img src="...">`)를 자동으로 파싱하여 지정한 로컬 폴더로 다운로드 및 복사해 주는 간편한 Python GUI 프로그램입니다.

## 🌟 주요 기능 (Features)

* **직관적인 GUI 환경:** 터미널 명령어 없이 마우스 클릭만으로 쉽게 사용할 수 있습니다. (`tkinter` 사용)
* **웹 및 로컬 이미지 완벽 지원:** * `http://` 또는 `https://`로 시작하는 웹 이미지 링크는 자동으로 다운로드합니다.
  * 상대 경로(예: `./images/logo.png`)로 지정된 로컬 이미지는 대상 폴더로 안전하게 복사합니다.
* **스마트한 파일명 지정 (중복 방지):**
  * **원본 파일명 사용:** 원본 파일명을 유지하며, 동일한 이름이 있을 경우 `(1)`, `(2)` 등 일련번호를 자동으로 부여하여 덮어쓰기를 방지합니다.
  * **사용자 지정:** 원하는 이름(예: `img`)을 입력하면 `img_1.png`, `img_2.jpg` 형태로 일괄 저장됩니다. 대상 폴더를 스캔하여 가장 큰 번호 다음부터 이어서 저장하는 스마트한 기능을 제공합니다.
* **실시간 진행 상황 로그:** 작업 진행 상태 및 성공/에러 여부를 GUI 화면 하단의 로그 뷰어에서 바로 확인할 수 있습니다.

---

## 🛠️ 설치 및 실행 방법 (Installation & Usage)

### 1. 사전 준비 (Prerequisites)
이 프로그램은 Python 3.x 환경에서 동작합니다. 아래 명령어를 통해 필수 라이브러리를 설치해 주세요.

```bash
pip install -r requirements.txt
```

### 2. 프로젝트 클론 (Clone)
```bash
git clone [https://github.com/](https://github.com/)[pixxie999]/[html-image-downloader].git
cd [html-image-downloader]
```

### 3. 프로그램 실행 (Run)
```bash
python html_image_extractor.py
```

### 💡 사용 방법 (How to use)
 - 프로그램이 실행되면 [파일 찾기] 버튼을 눌러 파싱할 .html 파일을 선택합니다.
 - [폴더 선택] 버튼을 눌러 이미지가 저장될 대상 폴더를 지정합니다.
 - 저장될 파일명 설정을 선택합니다. (원본 유지 또는 사용자 지정 이름)
 - [이미지 추출 및 저장 시작] 버튼을 클릭합니다.
 - 하단의 진행 상황 로그에서 결과물을 확인합니다.

### 📝 파일 구조 (File Structure)
 📦 [html-image-downloader]
 ┣ 📦 task
    ┗ 📜 html_image_extractor.py  # 메인 실행 파일 (GUI 및 파싱 로직)
 ┣ 📜 run_html_to_images.py  # 외부 실행 파일 (py 파일을 바로 실행하지 않을 경우)
 ┣ 📜 requirements.txt         # 필수 라이브러리 목록
 ┗ 📜 README.md                # 프로젝트 설명서

### 👨‍💻 기여 및 문의 (Contributing)
버그 리포트나 새로운 기능 제안은 언제든 환영합니다! Issues 탭을 이용해 주세요.

### 📄 라이선스 (License)
이 프로젝트는 MIT 라이선스를 따릅니다. 자유롭게 수정하고 배포하실 수 있습니다.
