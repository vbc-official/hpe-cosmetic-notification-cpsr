#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="351"
SKILL_SLUG="hpe-cosmetic-notification-cpsr"
REPO_URL="https://github.com/vbc-official/hpe-cosmetic-notification-cpsr.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Bảng công thức thành phần (Formula / INCI)" "Danh sách đầy đủ 100% thành phần theo tên danh pháp quốc tế INCI kèm tỷ lệ phần trăm (%) khối lượng từng chất."
  printf '  - %s: %s\n' "Giấy tờ pháp lý nhà sản xuất (CFS & LOA)" "Bản chính hoặc bản sao chứng thực CFS (còn hạn, hợp pháp hóa lãnh sự nếu nhập khẩu) và Thư ủy quyền (LOA) đúng mẫu."
  printf '  - %s: %s\n' "Thông tin sản phẩm & nhãn gốc" "Tên nhãn hàng, tên sản phẩm, dạng bào chế, mục đích sử dụng dự kiến, quy cách đóng gói và hình ảnh nhãn gốc/nhãn phụ."
  printf '  - %s: %s\n' "Hồ sơ an toàn sản phẩm (PIF / CPSR)" "Phiếu kiểm nghiệm lý hóa - vi sinh (COA), dữ liệu độ ổn định và Báo cáo đánh giá an toàn mỹ phẩm (CPSR) nếu sản xuất gia công."
  printf '  - %s: %s\n' "Giấy chứng nhận ĐKKD & Đủ điều kiện SX" "Giấy phép kinh doanh có ngành nghề mỹ phẩm (nhập khẩu) hoặc Giấy chứng nhận đủ điều kiện sản xuất mỹ phẩm (nội địa)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng rà soát công thức INCI đối chiếu Annex II-VII Hiệp định Mỹ phẩm ASEAN."
  printf '%s\n' "2. [ ] Phiếu công bố sản phẩm mỹ phẩm hoàn chỉnh kèm bộ CFS, LOA đã kiểm tra hợp pháp hóa lãnh sự."
  printf '%s\n' "3. [ ] Bản dự thảo Nhãn phụ tiếng Việt đúng quy định Nghị định 43/2017/NĐ-CP và cảnh báo thành phần."
  printf '%s\n' "4. [ ] Danh mục kiểm tra 4 phần Hồ sơ thông tin sản phẩm (PIF) lưu kho hậu kiểm."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
