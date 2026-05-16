# Internship 1 SDD

Khảo sát và đánh giá các phương pháp phát hiện giọng nói giả mạo
(*Speech Deepfake Detection*, SDD) trong khuôn khổ Thực tập 1.

Repository này chứa mã nguồn tái lập thí nghiệm, notebook đánh giá, script sinh
notebook, bản thảo báo cáo Markdown và mã nguồn LaTeX của báo cáo. Các tập dữ liệu
audio, checkpoint lớn và file kết quả `.pkl` không được đưa trực tiếp vào repository
public vì kích thước lớn và/hoặc phụ thuộc nguồn phân phối bên ngoài.

## Nội dung chính

- Hệ thống hoá bài toán SDD, các dạng tấn công, tập dữ liệu benchmark, nhóm kiến trúc
  mô hình và phương pháp đánh giá bằng Equal Error Rate (EER).
- Tái lập benchmark với năm mô hình chính: `LFCC+LCNN`, `AASIST`, `AASIST-L`,
  `XLS-R+AASIST`, `XLS-R+Nes2Net`.
- Đánh giá trên bốn tập dữ liệu: ASVspoof 2019 LA, ASVspoof 2021 DF,
  ASVspoof 5 Track 1 eval và In-the-Wild.
- Phân tích lỗi sơ bộ trên ASVspoof 5 theo attack ID, attack tag, codec, phân phối
  điểm số, tương quan điểm số và phần giao lỗi giữa các mô hình.

## Cấu trúc thư mục

```text
.
├── latex/      # Mã nguồn LaTeX của báo cáo
├── report/     # Bản báo cáo Markdown và ghi chú tổng hợp
├── notebooks/  # Notebook đánh giá và phân tích lỗi
└── scripts/    # Script sinh notebook và tiện ích kiểm tra/phân tích
```

Các thư mục/file kết quả lớn thường gặp trong bản làm việc nội bộ nhưng không bắt buộc
có trong bản public:

```text
results/        # results.pkl, checkpoint, bảng/plot phân tích lỗi
notebook_exports/
```

## Notebook đánh giá

Các notebook chính nằm trong `notebooks/`:

- `eval_asvspoof_2019.ipynb`: đánh giá ASVspoof 2019 LA eval split.
- `eval_asvspoof_2021.ipynb`: đánh giá ASVspoof 2021 DF eval split.
- `eval_asvspoof_5.ipynb`: đánh giá ASVspoof 5 Track 1 eval.
- `eval_in_the_wild.ipynb`: đánh giá tập In-the-Wild.
- `error_analysis.ipynb`: phân tích lỗi từ các file `results.pkl`.
- `visualize_asvspoof5_hard_errors.ipynb`: trực quan hoá một số mẫu lỗi khó trên ASVspoof 5.

Các notebook được thiết kế chủ yếu để chạy trên Kaggle GPU. Chúng giả định dữ liệu,
checkpoint và kết quả trung gian được gắn vào môi trường Kaggle dưới dạng Kaggle Dataset
hoặc được tải từ nguồn công khai khi notebook có hỗ trợ.

## Sinh lại notebook

Script sinh notebook chính:

```bash
python scripts/create_eval_notebooks.py
```

Script này tạo/cập nhật các notebook đánh giá trong `notebooks/` từ template chung, để
giữ thống nhất cách load dữ liệu, load mô hình, tính EER và lưu kết quả.

Một số script tiện ích khác:

- `scripts/create_asv5_hard_error_viz_notebook.py`: sinh notebook trực quan hoá lỗi khó ASVspoof 5.
- `scripts/_inspect_results.py`: kiểm tra nhanh nội dung file kết quả.
- `scripts/_validate_nb.py`, `_inspect_nb.py`, `_extract_cells.py`, `_dump_nb_cell.py`:
  tiện ích kiểm tra notebook trong quá trình phát triển.

## Định dạng kết quả

Mỗi notebook đánh giá lưu kết quả theo định dạng `results.pkl`:

```python
{
    "__metadata__": { ... },  # có thể có trong các file mới
    "<model_name>": {
        "eer": float,          # EER (%), càng thấp càng tốt
        "scores": np.ndarray,  # điểm bonafide
        "labels": np.ndarray,  # 1=bonafide, 0=spoof
    },
}
```

Quy ước chung:

- `bonafide` -> label `1`
- `spoof` -> label `0`
- score cao hơn nghĩa là mô hình tin mẫu đó là `bonafide` hơn

## Kết quả chính trong báo cáo

Bảng dưới là EER (%) của năm mô hình trong benchmark chính:

| Mô hình | ASV19 LA | ASV21 DF | ASV5 Track 1 | In-the-Wild |
|---|---:|---:|---:|---:|
| LFCC+LCNN | 19.64 | 33.81 | 42.31 | 70.23 |
| AASIST | 4.59 | 17.70 | 35.75 | 41.79 |
| AASIST-L | 6.74 | 19.13 | 37.29 | 45.28 |
| XLS-R+AASIST | 1.17 | 3.72 | **19.60** | 10.91 |
| XLS-R+Nes2Net | **0.45** | **2.93** | 21.58 | **5.57** |

AASIST3 có thể xuất hiện trong một số file kết quả thô, nhưng không được dùng trong
benchmark chính của báo cáo vì checkpoint công khai hiện tại đã deprecated và không
đại diện cho weights dùng trong paper.

## Biên dịch báo cáo LaTeX

Mã nguồn LaTeX nằm trong `latex/`. File chính là:

```text
latex/main.tex
```

Có thể biên dịch bằng TeX Live/MiKTeX, ví dụ:

```bash
cd latex
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

Nếu môi trường LaTeX thiếu package, cài thêm theo thông báo lỗi của trình biên dịch.

## Lưu ý về dữ liệu và checkpoint

Repository public không phân phối lại các tập dữ liệu gốc hoặc checkpoint lớn. Khi chạy
notebook, cần tự chuẩn bị hoặc gắn các nguồn tương ứng, ví dụ:

- ASVspoof 2019 LA
- ASVspoof 2021 DF
- ASVspoof 5 Track 1
- In-the-Wild audio deepfake dataset
- XLS-R 300M checkpoint
- checkpoint `XLS-R+AASIST`
- checkpoint `XLS-R+Nes2Net`

Các notebook có chú thích đường dẫn Kaggle/input kỳ vọng trong từng file.

## Liên kết

Repository public:

```text
https://github.com/minhbuibhm/internship-1-sdd
```

