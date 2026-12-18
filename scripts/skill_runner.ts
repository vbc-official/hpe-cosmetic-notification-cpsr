import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
