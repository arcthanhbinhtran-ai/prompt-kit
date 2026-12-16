# Văn phòng HOT – đội nhân viên AI

1 trưởng phòng + 6 nhân viên, chạy bằng Claude Code. Sếp chỉ nói chuyện với trưởng phòng.

```
hot-office/
├─ CLAUDE.md              quy chế trưởng phòng
├─ .claude/agents/        hồ sơ 6 nhân viên
├─ du-an.md               dự án đang chạy, thư mục, file mới nhất
├─ cong-cu.md             sổ đồ nghề từng nhân viên
├─ mau/                   mẫu phiếu giao việc, nhật ký, biên bản họp, phiếu phản biện
├─ giao-viec/             phiếu giao việc (mỗi việc một file)
├─ nhat-ky/               nhật ký theo ngày
├─ hop/                   biên bản họp
└─ phan-bien/             phiếu phản biện
```

Bài học chung dùng sổ `../bai-hoc.md` của repo. Hộp thư công văn giữa 2 tài khoản: GitHub Issues, mẫu `../.github/ISSUE_TEMPLATE/cong-van.md`.

## Bắt đầu trên một máy

1. Cài Claude Code, đăng nhập tài khoản của máy đó.
2. Cài plugin `prompt-kit` (để có các skill quy-chuan-ho-so, kiem-tra-ho-so…).
3. Clone repo, mở terminal tại `prompt-kit/hot-office`, gõ `claude`.
4. Máy văn phòng cần: SketchUp, Rhino, Blender đã nối MCP; Google Drive for desktop (ổ `G:`); `gh` đã đăng nhập GitHub.
5. Tạo nhãn issue một lần: `giao-viec`, `phan-bien`, `hoi-dap`, `hop`, `tk1`, `tk2`.

## Giao việc

- Cho trưởng phòng: `LTH: ra xong phần mặt đứng tuần này`
- Thẳng nhân viên: `NV Bản vẽ: sửa tờ CB-AR-15 theo ghi chú`
- Họp: `Họp` · `Họp LTH` · `Họp với NV Kiểm tra`
- Phản biện: `Phản biện phương án lam mặt tiền GVB`

## Hai tài khoản

| | Tài khoản 1 (PC văn phòng) | Tài khoản 2 |
|---|---|---|
| Vai chính | Trưởng phòng, Mô hình, Bản vẽ, Phối cảnh, Kiểm tra, Ngoại giao | Phản biện, nhận việc nặng khi tk1 hết hạn mức, Ngoại giao |
| Nhánh | `tk1/...` | `tk2/...` |

Chỉ sếp gộp pull request vào `main`.

## Lịch đề xuất

- 08:00 trưởng phòng rà phiếu, gửi kế hoạch ngày.
- 17:00 họp cuối ngày.
- Thứ Sáu 16:00 họp cuối tuần: bài học lặp → PR sửa skill.
