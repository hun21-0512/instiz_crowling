import requests
from bs4 import BeautifulSoup
from urllib.parse import quote
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import webbrowser

class InstizScraper:
    def __init__(self):
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36",
            "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
            "accept-encoding": "gzip, deflate, br, zstd",
            "accept-language": "ko-KR,ko;q=0.9",
            "cache-control": "max-age=0",
            "cookie": "INSTIZID=vd6csbbf1ta51alho4muaep0jf; mobile=1; nocheck=mb; usenight_cookie=1; _ga=GA1.1.534172139.1755499213; __gads=ID=55d3b0c05346b20d:T=1755499213:RT=1755500144:S=ALNI_MZmYOnpWBeA8yaTvTFwyWECuMzQNw; __gpi=UID=00001182146434bc:T=1755499213:RT=1755500144:S=ALNI_MaFAcZJPzYcaJb6nwdJI3YHz_UHNA; __eoi=ID=b46afbf2da417293:T=1755499213:RT=1755500144:S=AA-AfjaHk4VFGQFkT_G3AqXaeAVc; _ga_BWLLNQC3F5=GS2.1.s1755499213$o1$g1$t1755500145$j60$l0$h0; adfit_sdk_id=6511cd8b-83ce-4cd8-8af7-9f4c51cf1832",
            "priority": "u=0, i",
            "sec-ch-ua": "\"Not;A=Brand\";v=\"99\", \"Google Chrome\";v=\"139\", \"Chromium\";v=\"139\"",
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": "\"Windows\"",
            "sec-fetch-dest": "document",
            "sec-fetch-mode": "navigate",
            "sec-fetch-site": "none",
            "sec-fetch-user": "?1",
            "upgrade-insecure-requests": "1"
        }

    def collect_posts(self, page, search_word):
        encoded_search_word = quote(str(search_word))
        url = f"https://www.instiz.net/bbs/list.php?k={encoded_search_word}&id=name_enter&stype=9&category=2&page={page}"

        response = requests.get(url, headers=self.headers)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        posts = []
        for row in soup.select("tr[id^='list']"):
            title_tag = row.select_one("td.listsubject > a")
            if not title_tag:
                continue
            sbj_div = row.select_one("div.sbj")
            if sbj_div:
                title = ""
                comment_count = ""
                for node in sbj_div.children:
                    if getattr(node, 'name', None) == "span" and "cmt2" in node.get("class", []):
                        comment_count = node.get_text(strip=True)
                    elif isinstance(node, str):
                        title += node.strip()
                title = title.strip()
            else:
                title = title_tag.get_text(strip=True)
                comment_count = ""
            link = title_tag.get("href")
            regdate_tag = row.select_one("div.regdate")
            if regdate_tag:
                tb_spr = regdate_tag.select_one("span.tb_spr")
                if tb_spr:
                    time = ""
                    view = ""
                    found_tb_spr = False
                    for node in regdate_tag.children:
                        if getattr(node, 'name', None) == "span" and "tb_spr" in node.get("class", []):
                            found_tb_spr = True
                            continue
                        if not found_tb_spr:
                            if isinstance(node, str):
                                time += node.strip()
                        else:
                            if isinstance(node, str):
                                view += node.strip()
                    time = time.strip()
                    view = ''.join(filter(str.isdigit, view.strip()))
                else:
                    time = regdate_tag.get_text(strip=True)
                    view = ""
            else:
                time = ""
                view = ""
            posts.append({
                "제목": title,
                "작성시간": time,
                "조회수": view,
                "댓글수": comment_count,
                "링크": link
            })
        return posts

class InstizPostScraper:
    def __init__(self):
        self.headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/139.0.0.0 Safari/537.36"
            ),
            "accept": (
                "text/html,application/xhtml+xml,application/xml;"
                "q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,"
                "application/signed-exchange;v=b3;q=0.7"
            ),
            "accept-encoding": "gzip, deflate, br, zstd",
            "accept-language": "ko-KR,ko;q=0.9",
            "cache-control": "max-age=0",
            "cookie": (
                "INSTIZID=vd6csbbf1ta51alho4muaep0jf; mobile=1; nocheck=mb; "
                "usenight_cookie=1; _ga=GA1.1.534172139.1755499213; "
                "__gads=ID=55d3b0c05346b20d:T=1755499213:RT=1755500144:"
                "S=ALNI_MZmYOnpWBeA8yaTvTFwyWECuMzQNw; "
                "__gpi=UID=00001182146434bc:T=1755499213:RT=1755500144:"
                "S=ALNI_MaFAcZJPzYcaJb6nwdJI3YHz_UHNA; "
                "__eoi=ID=b46afbf2da417293:T=1755499213:RT=1755500144:"
                "S=AA-AfjaHk4VFGQFkT_G3AqXaeAVc; "
                "_ga_BWLLNQC3F5=GS2.1.s1755499213$o1$g1$t1755500145$j60$l0$h0; "
                "adfit_sdk_id=6511cd8b-83ce-4cd8-8af7-9f4c51cf1832"
            ),
            "priority": "u=0, i",
            "sec-ch-ua": (
                "\"Not;A=Brand\";v=\"99\", \"Google Chrome\";v=\"139\", "
                "\"Chromium\";v=\"139\""
            ),
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": "\"Windows\"",
            "sec-fetch-dest": "document",
            "sec-fetch-mode": "navigate",
            "sec-fetch-site": "none",
            "sec-fetch-user": "?1",
            "upgrade-insecure-requests": "1"
        }

    def collecting(self, url):
        response = requests.get(url, headers=self.headers)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        # 질문 제목 추출
        title_tag = soup.select_one('span#nowsubject')
        if title_tag:
            제목 = title_tag.get_text(strip=True)
        else:
            제목 = None

        # 본문 추출
        content_div = soup.select_one('div.memo_content')
        if content_div:
            본문 = content_div.get_text(separator='\n', strip=True)
        else:
            본문 = None

        date_tag = soup.select_one('a[itemprop="datePublished"]')
        if date_tag and date_tag.get('content'):
            작성일 = date_tag['content']
        else:
            작성일 = None

        # 조회수 추출
        hit_tag = soup.select_one('span#hit')
        if hit_tag:
            조회수 = hit_tag.text.strip()
        else:
            조회수 = None

        # 댓글 및 서브댓글 추출
        댓글_list = []
        comment_rows = soup.select('tr.cmt_view')
        for row in comment_rows:
            # 닉네임 추출
            nickname_tag = row.select_one('span.href')
            닉네임 = nickname_tag.get_text(strip=True) if nickname_tag else None

            # 댓글 내용 추출
            comment_tag = row.select_one('span[id^="n"]')
            댓글 = comment_tag.get_text(strip=True) if comment_tag else None

            # 작성일 추출
            date_tag = row.select_one('span.minitext')
            작성일 = date_tag.get('onmouseover', '').replace("$(this).html('", '').replace("')", '') if date_tag and date_tag.has_attr('onmouseover') else None

            # 서브댓글 추출
            서브댓글_list = []
            next_sibling = row.find_next_sibling()
            while next_sibling and next_sibling.name == 'tr' and 'cmt_view' not in next_sibling.get('class', []):
                break
            cmt_sb_divs = row.find_all_next('div', class_='cmt_sb', limit=5)
            for cmt_sb in cmt_sb_divs:
                sub_nickname_tag = cmt_sb.select_one('span.href')
                sub_닉네임 = sub_nickname_tag.get_text(strip=True) if sub_nickname_tag else None

                sub_comment_tag = cmt_sb.select_one('span[id^="n"]')
                sub_댓글 = sub_comment_tag.get_text(strip=True) if sub_comment_tag else None

                sub_date_tag = cmt_sb.select_one('span.minitext')
                sub_작성일 = sub_date_tag.get('onmouseover', '').replace("$(this).html('", '').replace("')", '') if sub_date_tag and sub_date_tag.has_attr('onmouseover') else None

                if sub_닉네임 or sub_댓글 or sub_작성일:
                    서브댓글_list.append({
                        "닉네임": sub_닉네임,
                        "댓글": sub_댓글,
                        "작성일": sub_작성일
                    })

            댓글_list.append({
                "닉네임": 닉네임,
                "댓글": 댓글,
                "작성일": 작성일,
                "서브댓글": 서브댓글_list
            })

        # 댓글을 all_post_comments에 저장하여 댓글 포함시 사용
        global all_post_comments
        if 댓글_list:
            all_post_comments.append({
                "제목": 제목,
                "본문": 본문,
                "작성일": 작성일,
                "조회수": 조회수,
                "댓글": 댓글_list,
                "url": url
            })

        return {
            "제목": 제목,
            "본문": 본문,
            "작성일": 작성일,
            "조회수": 조회수,
            "댓글": 댓글_list,
            "url" : url
        }

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import pandas as pd
import threading
import queue
import time

all_post_comments = list()

class InstizGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Instiz 게시글 수집기")
        self.root.geometry("800x600")

        self.search_word_var = tk.StringVar()
        self.posts_data = []  # 수집된 데이터를 저장할 리스트

        # 백그라운드 수집 중단용 플래그
        self.stop_collect_flag = threading.Event()
        # 현재 실행 중인 수집 스레드 객체 저장용
        self.collect_thread = None
        # 상세 수집 스레드
        self.detail_thread = None

        self.setup_ribbon()

    def on_treeview_click(self, event):
        item_id = self.tree.identify_row(event.y)
        col = self.tree.identify_column(event.x)
        if not item_id or not col:
            return
        col_num = int(col.replace('#', ''))
        if col_num == 5:
            url = self.tree.item(item_id, "values")[4]
            if url:
                webbrowser.open(url)

    # url을 직접 입력받아 상세 수집을 수행하는 함수로 변경
    def collect_post_details_by_url(self, input_url=None):
        # 기존 상세 스레드 종료 신호
        self.stop_collect_flag.set()
        if hasattr(self, "detail_thread") and self.detail_thread is not None:
            if self.detail_thread.is_alive():
                self.detail_thread.join(timeout=2)
            self.detail_thread = None

        # url 입력 받기
        if input_url is None:
            import tkinter.simpledialog
            url = tkinter.simpledialog.askstring("상세 수집", "상세 수집할 게시글의 URL을 입력하세요.\n(예: https://www.instiz.net/pt/123456789)")
            if not url:
                messagebox.showinfo("알림", "URL이 입력되지 않았습니다.")
                return
        else:
            url = input_url

        # url이 /로 시작하면 도메인 붙이기
        if url.startswith("/"):
            url = "https://www.instiz.net" + url

        urls = [url]

        # 상세 수집 스레드 함수
        def detail_worker(urls):
            self.stop_collect_flag.clear()
            for url in urls:
                if self.stop_collect_flag.is_set():
                    break
                try:
                    post_scraper = InstizPostScraper()
                    result = post_scraper.collecting(url)
                    제목 = result.get("제목", "")
                    본문 = result.get("본문", "")
                    작성일 = result.get("작성일", "")
                    조회수 = result.get("조회수", "")
                    댓글 = result.get("댓글", [])
                    url_ = result.get("url", url)
                    댓글_개수 = len(댓글)
                    
                    def insert_post():
                        # 헤더: 제목, 본문, 작성일, 조회수, 댓글, url
                        self.post_tree.insert(
                            "", "end",
                            values=(제목, 본문, 작성일, 조회수, 댓글_개수, url_)
                        )
                    self.post_tree.after(0, insert_post)
                except Exception as e:
                    def show_err():
                        messagebox.showerror("오류", f"상세 수집 중 오류 발생: {e}")
                    self.post_tree.after(0, show_err)

        self.detail_thread = threading.Thread(target=detail_worker, args=(urls,), daemon=True)
        self.detail_thread.start()

    def save_post_tree_with_comments_to_excel(self):
        import pandas as pd
        from tkinter import filedialog, messagebox

        # 트리뷰에서 데이터 추출
        global all_post_comments
        columns = ("인덱스", "제목", "본문", "작성일", "조회수", "댓글", "url", "댓글내용")
        data = []

        # (제목, 본문) 조합별 인덱스 부여
        index_map = {}
        current_index = 1

        for post in all_post_comments:
            제목 = post.get("제목", "")
            본문 = post.get("본문", "")
            작성일 = post.get("작성일", "")
            조회수 = post.get("조회수", "")
            댓글목록 = post.get("댓글", [])
            url = post.get("url", "")
            댓글_개수 = len(댓글목록)

            key = (제목, 본문)
            if key not in index_map:
                index_map[key] = current_index
                current_index += 1
            idx = index_map[key]

            if 댓글목록:
                for 댓글 in 댓글목록:
                    댓글내용 = 댓글.get("댓글", "") 
                    data.append((idx, 제목, 본문, 작성일, 조회수, 댓글_개수, url, 댓글내용))
            else:
                # 댓글이 없는 경우 댓글내용을 빈 문자열로 저장
                data.append((idx, 제목, 본문, 작성일, 조회수, 0, url, ""))
    
        if not data:
            messagebox.showinfo("알림", "저장할 데이터가 없습니다.")
            return

        df = pd.DataFrame(data, columns=columns)
        file_path = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=[("Excel files", "*.xlsx")],
            title="엑셀 파일로 저장 (댓글내용 포함)"
        )
        if file_path:
            try:
                df.to_excel(file_path, index=False)
                messagebox.showinfo("성공", "엑셀 파일로 저장되었습니다. (댓글내용 포함)")
            except Exception as e:
                messagebox.showerror("오류", f"엑셀 저장 중 오류 발생: {e}")


    def setup_ribbon(self):
        self.ribbon_frame = tk.Frame(self.root, bg="#e3eafc", height=80)
        self.ribbon_frame.pack(fill=tk.X)
        self.ribbon_frame.pack_propagate(False)

        self.ribbon_selected = tk.StringVar(value="게시판목록")

        self.board_list_frame = tk.Frame(self.root, bg="#f5f5f5")
        self.board_post_frame = tk.Frame(self.root, bg="#f5f5f5")  # 미리 생성

        # 화면 전환시 버벅임 방지: pack_forget 대신 raise 사용
        for frame in (self.board_list_frame, self.board_post_frame):
            frame.place(relx=0, rely=0.13, relwidth=1, relheight=0.87)  # ribbon 아래에 고정 위치
            frame.lower()  # 처음엔 모두 숨김

        search_area = tk.Frame(self.board_list_frame, bg="#f5f5f5")
        search_area.pack(fill=tk.X, pady=(10, 0), padx=20)

        board_search_label = tk.Label(
            search_area, text="검색어", font=("맑은 고딕", 12, "bold"), bg="#f5f5f5"
        )
        board_search_label.grid(row=0, column=0, padx=(0, 8), pady=8, sticky="w")

        board_search_entry = tk.Entry(
            search_area, textvariable=self.search_word_var, width=40, font=("맑은 고딕", 12)
        )
        board_search_entry.grid(row=0, column=1, padx=(0, 8), pady=8, ipady=6, sticky="w")

        board_search_entry.bind("<Return>", lambda event: self.collect())

        search_btn = tk.Button(
            search_area,
            text="검색",
            font=("맑은 고딕", 12, "bold"),
            bg="#2563eb",
            fg="white",
            activebackground="#1e40af",
            activeforeground="white",
            relief="raised",
            bd=2,
            padx=10,
            pady=0,
            cursor="hand2",
            height=1,
            command=self.collect
        )
        search_btn.grid(row=0, column=2, padx=(0, 10), pady=8, ipady=6, sticky="w")

        def clear_search():
            # 기존 스레드 종료 신호
            self.stop_collect_flag.set()
            # 기존 수집 스레드가 있다면 join (완전히 종료 대기)
            if hasattr(self, "collect_thread") and self.collect_thread is not None:
                if self.collect_thread.is_alive():
                    self.collect_thread.join(timeout=2)
                self.collect_thread = None
            # 기존 상세 스레드가 있다면 join
            if hasattr(self, "detail_thread") and self.detail_thread is not None:
                if self.detail_thread.is_alive():
                    self.detail_thread.join(timeout=2)
                self.detail_thread = None
            self.search_word_var.set("")
            for item in self.tree.get_children():
                self.tree.delete(item)
            for item in self.post_tree.get_children():
                self.post_tree.delete(item)
            self.posts_data = []

        clear_btn = tk.Button(
            search_area,
            text="지우기",
            font=("맑은 고딕", 12, "bold"),
            bg="#e11d48",
            fg="white",
            activebackground="#be123c",
            activeforeground="white",
            relief="raised",
            bd=2,
            padx=10,
            pady=0,
            cursor="hand2",
            height=1,
            command=clear_search
        )
        clear_btn.grid(row=0, column=3, padx=(0, 10), pady=8, ipady=6, sticky="w")

        page_range_frame = tk.Frame(self.board_list_frame, bg="#e0e7ff", bd=1, relief="groove")
        page_range_frame.pack(fill=tk.X, padx=14, pady=(0, 10))

        page_icon_label = tk.Label(
            page_range_frame,
            text="📄",
            font=("맑은 고딕", 14),
            bg="#e0e7ff",
            fg="#6366f1"
        )
        page_icon_label.pack(side=tk.LEFT, padx=(8, 2), pady=0)

        page_range_label = tk.Label(
            page_range_frame,
            text="페이지 범위",
            font=("맑은 고딕", 12, "bold"),
            bg="#e0e7ff",
            fg="#3730a3",
            anchor="e"
        )
        page_range_label.pack(side=tk.LEFT, padx=(0, 8), pady=0)

        def only_numeric_input(P):
            return P.isdigit() or P == ""

        vcmd = (self.root.register(only_numeric_input), "%P")

        start_entry_frame = tk.Frame(page_range_frame, bg="#e0e7ff")
        start_entry_frame.pack(side=tk.LEFT, padx=(0, 2), pady=0)
        self.start_page_var = tk.StringVar(value="1")
        start_page_entry = tk.Entry(
            start_entry_frame,
            textvariable=self.start_page_var,
            font=("맑은 고딕", 12),
            width=5,
            relief="flat",
            bd=0,
            highlightthickness=1,
            highlightbackground="#6366f1",
            highlightcolor="#6366f1",
            justify="center",
            bg="white",
            validate="key",
            validatecommand=vcmd
        )
        start_page_entry.pack(ipady=3, ipadx=2)
        
        tilde_label = tk.Label(
            page_range_frame,
            text="~",
            font=("맑은 고딕", 14, "bold"),
            bg="#e0e7ff",
            fg="#6366f1"
        )
        tilde_label.pack(side=tk.LEFT, padx=(2, 2), pady=0)

        end_entry_frame = tk.Frame(page_range_frame, bg="#e0e7ff")
        end_entry_frame.pack(side=tk.LEFT, padx=(0, 8), pady=0)
        self.end_page_var = tk.StringVar(value="0")
        end_page_entry = tk.Entry(
            end_entry_frame,
            textvariable=self.end_page_var,
            font=("맑은 고딕", 12),
            width=5,
            relief="flat",
            bd=0,
            highlightthickness=1,
            highlightbackground="#6366f1",
            highlightcolor="#6366f1",
            justify="center",
            bg="white",
            validate="key",
            validatecommand=vcmd
        )
        end_page_entry.pack(ipady=3, ipadx=2)

        page_hint_label = tk.Label(
            page_range_frame,
            text="(예: 1~0(끝까지))",
            font=("맑은 고딕", 10),
            bg="#e0e7ff",
            fg="#64748b"
        )
        page_hint_label.pack(side=tk.LEFT, padx=(0, 0), pady=0)

        self.tree = ttk.Treeview(self.board_list_frame, columns=("제목", "날짜", "조회수", "댓글수", "링크"), show="headings")
        self.tree.heading("제목", text="제목")
        self.tree.heading("댓글수", text="댓글수")
        self.tree.heading("조회수", text="조회수")
        self.tree.heading("링크", text="링크")
        self.tree.heading("날짜", text="날짜")
        self.tree.column("제목", width=200)
        self.tree.column("댓글수", width=60)
        self.tree.column("조회수", width=60)
        self.tree.column("링크", width=200)
        self.tree.column("날짜", width=80)
        self.tree.pack(fill=tk.BOTH, expand=True, pady=10)

        self.tree.bind("<Button-1>", self.on_treeview_click)

        btn_frame = tk.Frame(self.board_list_frame)
        btn_frame.pack(pady=5)

        save_btn = tk.Button(
            btn_frame, 
            text="엑셀로 저장", 
            command=self.save_to_excel,
            font=("맑은 고딕", 11, "bold"),
            bg="#2196F3", 
            fg="white",
            activebackground="#1976D2",
            activeforeground="white",
            relief="raised",
            bd=2,
            padx=10,
            pady=5,
            cursor="hand2"
        )
        save_btn.pack(side=tk.LEFT, padx=5)

        # 게시글 상세 트리뷰에서 url 클릭 시 링크 열기 함수 추가
        def on_post_tree_click(event):
            item_id = self.post_tree.identify_row(event.y)
            col = self.post_tree.identify_column(event.x)
            if not item_id or not col:
                return
            col_num = int(col.replace('#', ''))
            if col_num == 6:  # url 컬럼이 6번째
                url = self.post_tree.item(item_id, "values")[5]
                if url:
                    import webbrowser
                    webbrowser.open(url)
                    
        # 게시판글 프레임(상세)
        self.post_tree = ttk.Treeview(
            self.board_post_frame,
            columns=("제목", "본문", "작성일", "조회수", "댓글", "url"),
            show="headings"
        )
        
        self.on_post_tree_click = on_post_tree_click

        self.post_tree.heading("제목", text="제목")
        self.post_tree.heading("본문", text="본문")
        self.post_tree.heading("작성일", text="작성일")
        self.post_tree.heading("조회수", text="조회수")
        self.post_tree.heading("댓글", text="댓글")
        self.post_tree.heading("url", text="url", command=lambda: None)
        self.post_tree.bind("<Button-1>", self.on_post_tree_click)

        self.post_tree.column("제목", width=200, anchor="w")
        self.post_tree.column("본문", width=300, anchor="w")
        self.post_tree.column("작성일", width=100, anchor="center")
        self.post_tree.column("조회수", width=60, anchor="center")
        self.post_tree.column("댓글", width=200, anchor="w")
        self.post_tree.column("url", width=200, anchor="w")

        self.post_tree.pack(fill=tk.BOTH, expand=True, pady=10)

        post_btn_frame = tk.Frame(self.board_post_frame)
        post_btn_frame.pack(pady=5)

        # save_post_tree_with_comments_to_excel 기능의 버튼 추가
        save_with_comments_btn = tk.Button(
            post_btn_frame,
            text="엑셀(댓글포함) 저장",
            font=("맑은 고딕", 12, "bold"),
            bg="#059669",
            fg="white",
            activebackground="#047857",
            activeforeground="white",
            relief="raised",
            bd=2,
            padx=10,
            pady=5,
            cursor="hand2",
            command=self.save_post_tree_with_comments_to_excel
        )
        save_with_comments_btn.pack(side=tk.LEFT, padx=5)

        def save_post_tree_to_excel():
            import pandas as pd
            from tkinter import filedialog, messagebox

            # 트리뷰에서 데이터 추출
            columns = ("제목", "본문", "작성일", "조회수", "댓글", "url")
            data = []
            for row_id in self.post_tree.get_children():
                values = self.post_tree.item(row_id, "values")
                data.append(values)

            if not data:
                messagebox.showinfo("알림", "저장할 데이터가 없습니다.")
                return

            df = pd.DataFrame(data, columns=columns)
            file_path = filedialog.asksaveasfilename(
                defaultextension=".xlsx",
                filetypes=[("Excel files", "*.xlsx")],
                title="엑셀 파일로 저장"
            )
            if file_path:
                try:
                    df.to_excel(file_path, index=False)
                    messagebox.showinfo("성공", "엑셀 파일로 저장되었습니다.")
                except Exception as e:
                    messagebox.showerror("오류", f"엑셀 저장 중 오류 발생: {e}")

      
        post_save_btn = tk.Button(
            post_btn_frame,
            text="엑셀로 저장",
            command=save_post_tree_to_excel,
            font=("맑은 고딕", 11, "bold"),
            bg="#2196F3",
            fg="white",
            activebackground="#1976D2",
            activeforeground="white",
            relief="raised",
            bd=2,
            padx=10,
            pady=5,
            cursor="hand2"
        )
        post_save_btn.pack(side=tk.LEFT, padx=5)
    
        def select_ribbon(tab):
            self.ribbon_selected.set(tab)
            # pack_forget 대신 raise로 화면 전환
            if tab == "게시판목록":
                self.board_list_frame.lift()
            else:
                self.board_post_frame.lift()

        board_list_btn = tk.Button(
            self.ribbon_frame, text="게시판목록", font=("맑은 고딕", 11, "bold"),
            bg="#dbeafe", fg="#1e293b", relief="flat", padx=15, pady=5,
            command=lambda: select_ribbon("게시판목록")
        )
        board_list_btn.pack(side=tk.LEFT, padx=(10, 0), pady=5)

        board_post_btn = tk.Button(
            self.ribbon_frame, text="게시판글", font=("맑은 고딕", 11, "bold"),
            bg="#dbeafe", fg="#1e293b", relief="flat", padx=15, pady=5,
            command=lambda: select_ribbon("게시판글")
        )
        board_post_btn.pack(side=tk.LEFT, padx=(0, 10), pady=5)

        # 초기화면
        self.board_list_frame.lift()

        self.select_ribbon = select_ribbon

    def collect(self):
        try:
            all_post_comments.clear()
            # 기존 스레드 종료 신호
            self.stop_collect_flag.set()
            # 기존 스레드가 있다면 join (완전히 종료 대기)
            if hasattr(self, "collect_thread") and self.collect_thread is not None:
                if self.collect_thread.is_alive():
                    self.collect_thread.join(timeout=2)
                self.collect_thread = None
            for item in self.tree.get_children():
                self.tree.delete(item)
            self.posts_data = []
        except Exception as e:
            print(e)
        
        # 상세 트리뷰 초기화
        try:
            for row in self.post_tree.get_children():
                self.post_tree.delete(row)
        except:
            pass


        search_word = self.search_word_var.get()
        st_page = self.start_page_var.get()
        end_page = self.end_page_var.get()
        if not search_word or not st_page.isdigit() or not end_page.isdigit():
            messagebox.showerror("오류", "검색어와 페이지를 올바르게 입력하세요.")
            return

        scraper = InstizScraper()

        for row in self.tree.get_children():
            self.tree.delete(row)

        self.posts_data = []

        # 수집 시작 시 중단 플래그 해제
        self.stop_collect_flag.clear()

        import threading
        import queue

        def collect_worker(st_page, end_page):
            try:
                if int(end_page) == 0:
                    end_page = 99999
                seen_links = set()
                for p in range(int(st_page), int(end_page) + 1):
                    if self.stop_collect_flag.is_set():
                        break
                    posts = scraper.collect_posts(p, search_word)
                    for post in posts:
                        if self.stop_collect_flag.is_set():
                            break
                        title = post.get("제목", post.get("title", ""))
                        regdate = post.get("작성시간", post.get("regdate", ""))
                        view_count = post.get("조회수", post.get("view_count", ""))
                        comment_count = post.get("댓글수", post.get("comment_count", ""))
                        link = post.get("링크", post.get("link", ""))

                        if link in seen_links:
                            continue
                        seen_links.add(link)                        
                        self.collect_post_details_by_url(link)

                        def insert_to_tree(title=title, regdate=regdate, view_count=view_count, comment_count=comment_count, link=link):
                            self.tree.insert("", "end", values=(title, regdate, view_count, comment_count, link))
                        self.tree.after(0, insert_to_tree)

                        self.posts_data.append({
                            "제목": title,
                            "댓글수": comment_count,
                            "링크": link,
                            "작성시간": regdate,
                            "조회수": post.get("view_count", "")
                        })

            except Exception as e:
                messagebox.showerror("오류", f"수집 중 오류 발생: {e}")
                return

        # 새 스레드 객체를 저장
        self.collect_thread = threading.Thread(target=collect_worker, daemon=True, args=(st_page, end_page,))
        self.collect_thread.start()

    def save_to_excel(self):
        if not self.posts_data:
            messagebox.showwarning("경고", "저장할 데이터가 없습니다. 먼저 수집을 진행하세요.")
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=[("Excel 파일", "*.xlsx"), ("모든 파일", "*.*")]
        )
        if not file_path:
            return

        try:
            df = pd.DataFrame(self.posts_data)
            df.to_excel(file_path, index=False)
            messagebox.showinfo("성공", f"엑셀 파일로 저장되었습니다:\n{file_path}")
        except Exception as e:
            messagebox.showerror("오류", f"엑셀 저장 중 오류 발생: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = InstizGUI(root)
    root.mainloop()