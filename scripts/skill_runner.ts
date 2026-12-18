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
