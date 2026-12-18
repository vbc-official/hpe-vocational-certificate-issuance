<#
.SYNOPSIS
PowerShell runner for standalone skill repository hpe-vocational-certificate-issuance.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/hpe-vocational-certificate-issuance'
)

$ErrorActionPreference = 'Stop'
$SkillId = '374'
$SkillSlug = 'hpe-vocational-certificate-issuance'
$RepoUrl = 'https://github.com/vbc-official/hpe-vocational-certificate-issuance.git'

$RequiredInputs = @(
    @{ Field = 'Loại chứng chỉ/chứng nhận cấp phát'; Detail = 'Chứng chỉ quốc gia (phôi do Bộ/Sở cấp hoặc tự chủ in theo quy định) hay Chứng nhận hoàn thành khóa học nội bộ.' },
    @{ Field = 'Danh sách học viên đủ điều kiện'; Detail = 'Quyết định công nhận tốt nghiệp/hoàn thành khóa học kèm bảng điểm, ngày sinh, nơi sinh, số CCCD đã đối chiếu.' },
    @{ Field = 'Thông tin kho lưu trữ phôi'; Detail = 'Tủ khóa an toàn, nhân sự thủ kho/giáo vụ phụ trách phôi và quy trình bàn giao.' },
    @{ Field = 'Cơ quan chủ quản tiếp nhận báo cáo'; Detail = 'Sở Giáo dục và Đào tạo hoặc Sở Lao động - Thương binh và Xã hội / cơ quan quản lý giáo dục nghề nghiệp địa phương.' }
)
$Checklist = @(
    'Quy chế nội bộ về quản lý, bảo mật và cấp phát phôi chứng chỉ, sổ gốc.',
    'Mẫu Sổ gốc cấp chứng chỉ và Sổ theo dõi nhập - xuất - tồn phôi theo số seri.',
    'Mẫu Biên bản xử lý, hủy bỏ phôi chứng chỉ in hỏng hoặc mất mát.',
    'Biểu mẫu Báo cáo định kỳ tình hình sử dụng phôi và cấp phát chứng chỉ nộp cơ quan quản lý giáo dục.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Quản lý phôi chứng chỉ, sổ cấp bằng và báo cáo cơ quan giáo dục'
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
