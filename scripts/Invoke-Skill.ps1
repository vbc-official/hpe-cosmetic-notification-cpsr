<#
.SYNOPSIS
PowerShell runner for standalone skill repository hpe-cosmetic-notification-cpsr.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/hpe-cosmetic-notification-cpsr'
)

$ErrorActionPreference = 'Stop'
$SkillId = '351'
$SkillSlug = 'hpe-cosmetic-notification-cpsr'
$RepoUrl = 'https://github.com/vbc-official/hpe-cosmetic-notification-cpsr.git'

$RequiredInputs = @(
    @{ Field = 'Bảng công thức thành phần (Formula / INCI)'; Detail = 'Danh sách đầy đủ 100% thành phần theo tên danh pháp quốc tế INCI kèm tỷ lệ phần trăm (%) khối lượng từng chất.' },
    @{ Field = 'Giấy tờ pháp lý nhà sản xuất (CFS & LOA)'; Detail = 'Bản chính hoặc bản sao chứng thực CFS (còn hạn, hợp pháp hóa lãnh sự nếu nhập khẩu) và Thư ủy quyền (LOA) đúng mẫu.' },
    @{ Field = 'Thông tin sản phẩm & nhãn gốc'; Detail = 'Tên nhãn hàng, tên sản phẩm, dạng bào chế, mục đích sử dụng dự kiến, quy cách đóng gói và hình ảnh nhãn gốc/nhãn phụ.' },
    @{ Field = 'Hồ sơ an toàn sản phẩm (PIF / CPSR)'; Detail = 'Phiếu kiểm nghiệm lý hóa - vi sinh (COA), dữ liệu độ ổn định và Báo cáo đánh giá an toàn mỹ phẩm (CPSR) nếu sản xuất gia công.' },
    @{ Field = 'Giấy chứng nhận ĐKKD & Đủ điều kiện SX'; Detail = 'Giấy phép kinh doanh có ngành nghề mỹ phẩm (nhập khẩu) hoặc Giấy chứng nhận đủ điều kiện sản xuất mỹ phẩm (nội địa).' }
)
$Checklist = @(
    'Bảng rà soát công thức INCI đối chiếu Annex II-VII Hiệp định Mỹ phẩm ASEAN.',
    'Phiếu công bố sản phẩm mỹ phẩm hoàn chỉnh kèm bộ CFS, LOA đã kiểm tra hợp pháp hóa lãnh sự.',
    'Bản dự thảo Nhãn phụ tiếng Việt đúng quy định Nghị định 43/2017/NĐ-CP và cảnh báo thành phần.',
    'Danh mục kiểm tra 4 phần Hồ sơ thông tin sản phẩm (PIF) lưu kho hậu kiểm.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Lập hồ sơ Công bố sản phẩm mỹ phẩm và kiểm tra bảng thành phần'
            Category = 'Y tế, Dược, Mỹ phẩm, TPCN & Giáo dục'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
