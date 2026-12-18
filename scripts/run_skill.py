#!/usr/bin/env python3
"""Python runner and input validator for hpe-vocational-certificate-issuance."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "374",
  "slug": "hpe-vocational-certificate-issuance",
  "title": "Quản lý phôi chứng chỉ, sổ cấp bằng và báo cáo cơ quan giáo dục",
  "description": "Thiết lập quy trình quản lý phôi văn bằng, chứng chỉ, lập sổ gốc cấp phát, quy định in ấn - bảo mật - hủy bỏ phôi hỏng và chế độ báo cáo định kỳ cho Sở GD&ĐT hoặc cơ quan quản lý giáo dục nghề nghiệp.",
  "category": "Y tế, Dược, Mỹ phẩm, TPCN & Giáo dục",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Loại chứng chỉ/chứng nhận cấp phát",
      "detail": "Chứng chỉ quốc gia (phôi do Bộ/Sở cấp hoặc tự chủ in theo quy định) hay Chứng nhận hoàn thành khóa học nội bộ."
    },
    {
      "field": "Danh sách học viên đủ điều kiện",
      "detail": "Quyết định công nhận tốt nghiệp/hoàn thành khóa học kèm bảng điểm, ngày sinh, nơi sinh, số CCCD đã đối chiếu."
    },
    {
      "field": "Thông tin kho lưu trữ phôi",
      "detail": "Tủ khóa an toàn, nhân sự thủ kho/giáo vụ phụ trách phôi và quy trình bàn giao."
    },
    {
      "field": "Cơ quan chủ quản tiếp nhận báo cáo",
      "detail": "Sở Giáo dục và Đào tạo hoặc Sở Lao động - Thương binh và Xã hội / cơ quan quản lý giáo dục nghề nghiệp địa phương."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm soát nhập kho, bảo mật phôi chứng chỉ và lập Sổ theo dõi phôi",
      "actions": [
        "Kiểm đếm từng số seri phôi khi nhận từ cơ quan cấp hoặc nhà in hợp pháp; ghi nhận vào Sổ theo dõi nhập - xuất - tồn phôi và bảo quản trong tủ khóa riêng chống ẩm, chống cháy.",
        "Phân biệt rõ Chứng chỉ thuộc hệ thống văn bằng quốc dân (tuân thủ chặt mẫu Bộ/Sở) với Giấy chứng nhận hoàn thành khóa học nội bộ (không dùng tiêu đề gây nhầm lẫn là văn bằng quốc gia)."
      ]
    },
    {
      "stepTitle": "Đối chiếu dữ liệu học viên trước khi in (Zero-Error Verification)",
      "actions": [
        "Yêu cầu học viên kiểm tra và xác nhận lại Họ tên, Ngày tháng năm sinh, Nơi sinh, Giới tính theo đúng CCCD/Giấy khai sinh trước khi đưa vào danh sách in.",
        "Ban hành Quyết định công nhận kết quả hoàn thành khóa học có chữ ký của Giám đốc trung tâm làm căn cứ duy nhất để xuất phôi in."
      ]
    },
    {
      "stepTitle": "In ấn, ký đóng dấu và Ghi chép Sổ gốc cấp phát",
      "actions": [
        "In thông tin lên phôi, gán Số hiệu và Số vào sổ cấp chứng chỉ theo quy tắc đánh số liên tục không trùng lặp.",
        "Ghi đầy đủ vào Sổ gốc cấp chứng chỉ (bản giấy đóng dấu giáp lai và bản điện tử sao lưu), trình Giám đốc ký tươi (hoặc ký số theo quy định mới) và đóng dấu đỏ đúng vị trí."
      ]
    },
    {
      "stepTitle": "Xử lý phôi in hỏng, chỉnh sửa sai sót và Cấp bản sao từ sổ gốc",
      "actions": [
        "Đối với phôi in hỏng/viết sai: tuyệt đối không tự ý vứt bỏ; phải gạch chéo ghi 'HỎNG', lưu giữ nguyên tờ phôi hỏng để lập Biên bản hủy phôi có hội đồng chứng kiến và báo cáo cơ quan quản lý.",
        "Khi học viên làm mất chứng chỉ: không cấp lại bản chính; thực hiện cấp Bản sao chứng chỉ từ Sổ gốc (ghi đúng chữ 'BẢN SAO' và thông tin theo sổ gốc)."
      ]
    },
    {
      "stepTitle": "Trả chứng chỉ, Công khai tra cứu và Báo cáo định kỳ",
      "actions": [
        "Khi trả chứng chỉ cho học viên, yêu cầu ký nhận vào Sổ gốc (hoặc Sổ giao nhận) kèm đối chiếu CCCD; nếu nhận thay phải có giấy ủy quyền.",
        "Công khai danh sách số hiệu chứng chỉ đã cấp trên website đơn vị (nếu thuộc diện bắt buộc) và nộp Báo cáo tình hình sử dụng phôi, cấp phát chứng chỉ định kỳ cho Sở GD&ĐT."
      ]
    }
  ],
  "rules": [
    "Quy tắc bảo quản Sổ gốc cấp phát văn bằng, chứng chỉ: Lưu trữ VĨNH VIỄN tại đơn vị cấp phát (kể cả khi chuyển địa điểm hay giải thể phải bàn giao cho cơ quan quản lý cấp trên).",
    "Phương trình cân bằng phôi (Phải khớp 100%): Tổng phôi nhập = Phôi đã cấp hợp lệ + Phôi in hỏng (có biên bản hủy/lưu) + Phôi tồn kho chưa sử dụng.",
    "Tuyệt đối cấm: Cấp chứng chỉ khi chưa có Quyết định công nhận tốt nghiệp, hoặc tự ý thiết kế 'Chứng chỉ' giống mẫu bằng quốc gia khi chỉ là khóa học kỹ năng ngắn hạn."
  ],
  "pitfalls": [
    "Làm thất lạc phôi chứng chỉ in hỏng mà không lập biên bản hủy, dẫn đến mất cân đối số seri phôi khi thanh tra kiểm tra.",
    "In sai ngày sinh hoặc tên học viên do không đối chiếu với CCCD trước khi in, sau đó tự ý tẩy xóa sửa trực tiếp trên chứng chỉ.",
    "Không lưu giữ Sổ gốc cấp chứng chỉ cẩn thận hoặc không sao lưu dữ liệu điện tử dẫn đến không thể tra cứu xác minh cho học viên cũ."
  ],
  "checklist": [
    "Quy chế nội bộ về quản lý, bảo mật và cấp phát phôi chứng chỉ, sổ gốc.",
    "Mẫu Sổ gốc cấp chứng chỉ và Sổ theo dõi nhập - xuất - tồn phôi theo số seri.",
    "Mẫu Biên bản xử lý, hủy bỏ phôi chứng chỉ in hỏng hoặc mất mát.",
    "Biểu mẫu Báo cáo định kỳ tình hình sử dụng phôi và cấp phát chứng chỉ nộp cơ quan quản lý giáo dục."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
