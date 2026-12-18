#!/usr/bin/env python3
"""Python runner and input validator for hpe-cosmetic-notification-cpsr."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "351",
  "slug": "hpe-cosmetic-notification-cpsr",
  "title": "Lập hồ sơ Công bố sản phẩm mỹ phẩm và kiểm tra bảng thành phần",
  "description": "Hướng dẫn chuẩn bị hồ sơ công bố sản phẩm mỹ phẩm nhập khẩu hoặc sản xuất trong nước, rà soát công thức theo Hiệp định Mỹ phẩm ASEAN, kiểm tra CFS, LOA và hoàn thiện Báo cáo đánh giá an toàn mỹ phẩm (CPSR).",
  "category": "Y tế, Dược, Mỹ phẩm, TPCN & Giáo dục",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Bảng công thức thành phần (Formula / INCI)",
      "detail": "Danh sách đầy đủ 100% thành phần theo tên danh pháp quốc tế INCI kèm tỷ lệ phần trăm (%) khối lượng từng chất."
    },
    {
      "field": "Giấy tờ pháp lý nhà sản xuất (CFS & LOA)",
      "detail": "Bản chính hoặc bản sao chứng thực CFS (còn hạn, hợp pháp hóa lãnh sự nếu nhập khẩu) và Thư ủy quyền (LOA) đúng mẫu."
    },
    {
      "field": "Thông tin sản phẩm & nhãn gốc",
      "detail": "Tên nhãn hàng, tên sản phẩm, dạng bào chế, mục đích sử dụng dự kiến, quy cách đóng gói và hình ảnh nhãn gốc/nhãn phụ."
    },
    {
      "field": "Hồ sơ an toàn sản phẩm (PIF / CPSR)",
      "detail": "Phiếu kiểm nghiệm lý hóa - vi sinh (COA), dữ liệu độ ổn định và Báo cáo đánh giá an toàn mỹ phẩm (CPSR) nếu sản xuất gia công."
    },
    {
      "field": "Giấy chứng nhận ĐKKD & Đủ điều kiện SX",
      "detail": "Giấy phép kinh doanh có ngành nghề mỹ phẩm (nhập khẩu) hoặc Giấy chứng nhận đủ điều kiện sản xuất mỹ phẩm (nội địa)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Sàng lọc công thức theo Phụ lục Hiệp định Mỹ phẩm ASEAN",
      "actions": [
        "Đối chiếu toàn bộ mã INCI trong công thức với Annex II (chất cấm), Annex III (giới hạn nồng độ và cảnh báo bắt buộc) và Annex IV/VI/VII.",
        "Kiểm tra tổng tỷ lệ phần trăm các thành phần phải cộng đúng 100%, không dùng khoảng dao động mơ hồ và chuẩn hóa tên thực vật theo chi - loài."
      ]
    },
    {
      "stepTitle": "Kiểm tra tính hợp lệ của CFS, LOA và PIF",
      "actions": [
        "Xác minh CFS được cấp bởi cơ quan có thẩm quyền nước xuất xứ, thể hiện sản phẩm được phép lưu hành tự do và đã hợp pháp hóa lãnh sự (trừ nước được miễn).",
        "Kiểm tra LOA có đầy đủ chữ ký, con dấu, phạm vi ủy quyền đứng tên công bố tại Việt Nam và đồng bộ thông tin với Giấy ĐKKD của đơn vị nhập khẩu."
      ]
    },
    {
      "stepTitle": "Chuẩn hóa tên sản phẩm, dạng bào chế và tính năng công dụng",
      "actions": [
        "Loại bỏ các từ ngữ gây hiểu nhầm sản phẩm là thuốc chữa bệnh (như điều trị, trị mụn, kháng viêm, tái tạo tế bào, giảm đau) khỏi tên và mục đích sử dụng.",
        "Đảm bảo tính năng công bố phù hợp với hướng dẫn phân loại công dụng mỹ phẩm của ASEAN (làm sạch, dưỡng ẩm, chống nắng, làm thơm, bảo vệ da/tóc)."
      ]
    },
    {
      "stepTitle": "Kê khai Phiếu công bố và nộp hồ sơ trực tuyến",
      "actions": [
        "Điền đầy đủ 12 mục trên Phiếu công bố sản phẩm mỹ phẩm qua Cổng thông tin một cửa quốc gia (Cục Quản lý Dược - Bộ Y tế) hoặc Sở Y tế (hàng nội địa).",
        "Đính kèm bản scan CFS, LOA, bảng thành phần, nộp lệ phí thẩm định theo quy định và theo dõi trạng thái phản hồi hồ sơ."
      ]
    },
    {
      "stepTitle": "Xử lý công văn sửa đổi bổ sung và lưu trữ hồ sơ PIF",
      "actions": [
        "Nếu có yêu cầu sửa đổi, bổ sung, rà soát đúng nội dung thiếu sót (thường do sai tên INCI, thiếu cảnh báo Annex III hoặc lỗi LOA) và nộp lại đúng hạn.",
        "Khi có Số tiếp nhận Phiếu công bố, tổng hợp đầy đủ bộ Hồ sơ thông tin sản phẩm (PIF - 4 phần) lưu tại trụ sở để sẵn sàng hậu kiểm."
      ]
    }
  ],
  "rules": [
    "Tổng tỷ lệ % thành phần trong bảng công thức = 100.00% (cho phép làm tròn hợp lý nhưng không được thiếu hoặc vượt 100%).",
    "Thời hạn hiệu lực của Số tiếp nhận Phiếu công bố mỹ phẩm = 05 năm kể từ ngày cấp; phải công bố lại trước khi hết hạn hoặc khi thay đổi công thức/nhà sản xuất.",
    "Quy tắc 6 tiêu chí ranh giới Mỹ phẩm vs Thuốc: Vị trí tiếp xúc (bề mặt ngoài cơ thể, răng, niêm mạc miệng) + Thành phần cho phép + Công dụng không điều trị bệnh lý."
  ],
  "pitfalls": [
    "Sử dụng tên thương mại hoặc tên chung thay cho danh pháp quốc tế INCI chuẩn dẫn đến bị từ chối hồ sơ công bố.",
    "Thiếu câu cảnh báo bắt buộc trên nhãn phụ đối với các chất nằm trong Annex III (ví dụ AHA nồng độ cao, Salicylic acid, Fluor, Hydrogen peroxide).",
    "Không lưu giữ Hồ sơ thông tin sản phẩm (PIF) tại địa chỉ công ty đứng tên công bố, dẫn đến bị xử phạt nặng hoặc thu hồi số công bố khi thanh tra hậu kiểm."
  ],
  "checklist": [
    "Bảng rà soát công thức INCI đối chiếu Annex II-VII Hiệp định Mỹ phẩm ASEAN.",
    "Phiếu công bố sản phẩm mỹ phẩm hoàn chỉnh kèm bộ CFS, LOA đã kiểm tra hợp pháp hóa lãnh sự.",
    "Bản dự thảo Nhãn phụ tiếng Việt đúng quy định Nghị định 43/2017/NĐ-CP và cảnh báo thành phần.",
    "Danh mục kiểm tra 4 phần Hồ sơ thông tin sản phẩm (PIF) lưu kho hậu kiểm."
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


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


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
