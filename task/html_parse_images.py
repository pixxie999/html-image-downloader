import os
import re
import shutil
import requests
import tkinter as tk
from tkinter import filedialog, messagebox
from bs4 import BeautifulSoup
from urllib.parse import urlparse

def select_html_file():
    """HTML 파일 선택 다이얼로그를 엽니다."""
    filepath = filedialog.askopenfilename(
        title="HTML 파일 선택",
        filetypes=(("HTML files", "*.html *.htm"), ("All files", "*.*"))
    )
    if filepath:
        html_path_var.set(filepath)

def select_save_folder():
    """저장할 대상 폴더 선택 다이얼로그를 엽니다."""
    folderpath = filedialog.askdirectory(title="저장할 폴더 선택")
    if folderpath:
        save_folder_var.set(folderpath)

def toggle_custom_entry():
    """사용자 지정 이름 입력칸의 활성화/비활성화 상태를 전환합니다."""
    if filename_mode_var.get() == "custom":
        custom_name_entry.config(state="normal")
    else:
        custom_name_entry.config(state="disabled")

def get_unique_filename(folder, filename):
    """(원본 이름 모드용) 동일한 파일명이 존재할 경우 이름 뒤에 (1), (2) 등을 붙입니다."""
    name, ext = os.path.splitext(filename)
    counter = 1
    unique_filename = filename
    
    while os.path.exists(os.path.join(folder, unique_filename)):
        unique_filename = f"{name}({counter}){ext}"
        counter += 1
        
    return unique_filename

def get_next_custom_index(folder, prefix):
    """(사용자 지정 모드용) 폴더 내에 '접두사_숫자' 패턴의 파일 중 가장 큰 숫자를 찾아 +1을 반환합니다."""
    max_idx = 0
    # 파일명 형식이 "지정이름_숫자.확장자" 인 것을 찾는 정규표현식
    pattern = re.compile(rf"^{re.escape(prefix)}_(\d+)(?:\.[^.]+)?$")
    
    for filename in os.listdir(folder):
        match = pattern.match(filename)
        if match:
            idx = int(match.group(1))
            if idx > max_idx:
                max_idx = idx
                
    return max_idx + 1

def download_images():
    """HTML 파일을 읽고 이미지를 추출하여 저장합니다."""
    html_file = html_path_var.get()
    save_folder = save_folder_var.get()
    mode = filename_mode_var.get()
    custom_prefix = custom_prefix_var.get().strip()

    # 입력값 검증
    if not html_file or not os.path.exists(html_file):
        messagebox.showwarning("경고", "유효한 HTML 파일을 선택해주세요.")
        return
    if not save_folder or not os.path.exists(save_folder):
        messagebox.showwarning("경고", "유효한 저장 폴더를 설정해주세요.")
        return
    if mode == "custom" and not custom_prefix:
        messagebox.showwarning("경고", "사용자 지정 파일명을 입력해주세요.")
        return

    try:
        # HTML 파일 읽기
        with open(html_file, 'r', encoding='utf-8') as f:
            soup = BeautifulSoup(f, 'html.parser')
        
        img_tags = soup.find_all('img')
        if not img_tags:
            messagebox.showinfo("알림", "HTML 문서 내에 이미지 태그(<img src=...>)가 없습니다.")
            return

        html_dir = os.path.dirname(html_file)
        success_count = 0

        # 사용자 지정 모드일 경우 시작할 인덱스 번호 탐색
        custom_index = 1
        if mode == "custom":
            custom_index = get_next_custom_index(save_folder, custom_prefix)

        # 로그 초기화
        log_text.config(state=tk.NORMAL)
        log_text.delete(1.0, tk.END)

        for img in img_tags:
            src = img.get('src')
            if not src:
                continue

            # 원본 파일명 및 확장자 추출
            original_filename = os.path.basename(urlparse(src).path)
            if not original_filename:
                original_filename = f"unnamed_image"
            
            _, ext = os.path.splitext(original_filename)
            if not ext:
                ext = ".png" # 확장자가 없는 경우 기본값

            # 저장될 파일명 결정
            if mode == "original":
                base_filename = original_filename
                filename = get_unique_filename(save_folder, base_filename)
            else:
                # 사용자 지정 모드: 탐색한 번호부터 순차적으로 부여
                filename = f"{custom_prefix}_{custom_index}{ext}"
            
            save_path = os.path.join(save_folder, filename)

            try:
                is_success = False
                # 1. src가 웹 URL인 경우 (다운로드)
                if src.startswith(('http://', 'https://')):
                    response = requests.get(src, stream=True)
                    response.raise_for_status()
                    with open(save_path, 'wb') as out_file:
                        shutil.copyfileobj(response.raw, out_file)
                    log_text.insert(tk.END, f"[웹 다운로드] {filename}\n")
                    is_success = True
                
                # 2. src가 로컬 경로인 경우 (파일 복사)
                else:
                    local_img_path = os.path.join(html_dir, src)
                    local_img_path = os.path.normpath(local_img_path)

                    if os.path.exists(local_img_path):
                        shutil.copy2(local_img_path, save_path)
                        log_text.insert(tk.END, f"[로컬 복사] {filename}\n")
                        is_success = True
                    else:
                        log_text.insert(tk.END, f"[실패 - 파일 없음] {src}\n")

                if is_success:
                    success_count += 1
                    if mode == "custom":
                        custom_index += 1 # 성공시에만 인덱스 1 증가

            except Exception as e:
                log_text.insert(tk.END, f"[에러] {filename} 처리 중 오류: {e}\n")

        log_text.config(state=tk.DISABLED)
        messagebox.showinfo("완료", f"총 {success_count}개의 이미지 처리가 완료되었습니다.\n저장 폴더를 확인해주세요.")

    except Exception as e:
        messagebox.showerror("에러", f"HTML 파일 처리 중 예상치 못한 오류가 발생했습니다:\n{e}")

# === GUI 설정 ===
app = tk.Tk()
app.title("HTML 이미지 파서 & 다운로더")
app.geometry("550x520")
app.resizable(False, False)

html_path_var = tk.StringVar()
save_folder_var = tk.StringVar()
filename_mode_var = tk.StringVar(value="original") # 기본값: 원본사용
custom_prefix_var = tk.StringVar()

# 1. HTML 파일 선택 섹션
tk.Label(app, text="1. HTML 파일 선택", font=("Arial", 10, "bold")).pack(anchor="w", padx=15, pady=(15, 5))
frame1 = tk.Frame(app)
frame1.pack(fill="x", padx=15)
tk.Entry(frame1, textvariable=html_path_var, state="readonly").pack(side="left", fill="x", expand=True)
tk.Button(frame1, text="파일 찾기", command=select_html_file).pack(side="right", padx=(10, 0))

# 2. 저장 폴더 선택 섹션
tk.Label(app, text="2. 이미지 저장 폴더 설정", font=("Arial", 10, "bold")).pack(anchor="w", padx=15, pady=(15, 5))
frame2 = tk.Frame(app)
frame2.pack(fill="x", padx=15)
tk.Entry(frame2, textvariable=save_folder_var, state="readonly").pack(side="left", fill="x", expand=True)
tk.Button(frame2, text="폴더 선택", command=select_save_folder).pack(side="right", padx=(10, 0))

# 3. 파일명 설정 섹션
tk.Label(app, text="3. 저장될 파일명 설정", font=("Arial", 10, "bold")).pack(anchor="w", padx=15, pady=(15, 5))
frame3 = tk.Frame(app)
frame3.pack(fill="x", padx=15)

tk.Radiobutton(frame3, text="원본 파일명 사용", variable=filename_mode_var, value="original", command=toggle_custom_entry).pack(side="left")
tk.Radiobutton(frame3, text="사용자 지정:", variable=filename_mode_var, value="custom", command=toggle_custom_entry).pack(side="left", padx=(10, 5))

custom_name_entry = tk.Entry(frame3, textvariable=custom_prefix_var, state="disabled")
custom_name_entry.pack(side="left", fill="x", expand=True)
tk.Label(frame3, text="_1, _2 ... 형식으로 저장됨", font=("Arial", 8), fg="gray").pack(side="left", padx=(5, 0))

# 4. 실행 버튼
tk.Button(app, text="이미지 추출 및 저장 시작", command=download_images, bg="#4CAF50", fg="white", font=("Arial", 11, "bold")).pack(pady=20, ipadx=10, ipady=5)

# 5. 로그 뷰어
tk.Label(app, text="진행 상황 로그", font=("Arial", 9)).pack(anchor="w", padx=15)
log_text = tk.Text(app, height=10, state=tk.DISABLED, bg="#F0F0F0")
log_text.pack(fill="both", expand=True, padx=15, pady=(0, 15))

app.mainloop()