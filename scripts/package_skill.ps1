# PowerShell script to package the skill for Claude Code
# Usage: .\package_skill.ps1

$SkillDir = "D:\cc\product-design-assistant"
$OutputDir = "D:\cc\product-design-assistant\dist"
$SkillName = "product-design-assistant"

Write-Host "=== 打包产品设计助手Skill ===" -ForegroundColor Green

# 创建输出目录
if (Test-Path $OutputDir) {
    Remove-Item -Recurse -Force $OutputDir
}
New-Item -ItemType Directory -Force -Path $OutputDir | Out-Null

# 创建临时目录用于打包
$TempDir = "$OutputDir\temp"
New-Item -ItemType Directory -Force -Path $TempDir | Out-Null

# 复制skill文件到临时目录
Write-Host "复制skill文件..."
Copy-Item -Recurse -Path "$SkillDir\*" -Destination $TempDir -Exclude "dist", "node_modules", "*.pyc", "__pycache__"

# 验证必需文件
$RequiredFiles = @("SKILL.md", "scripts", "references", "assets")
$MissingFiles = @()

foreach ($file in $RequiredFiles) {
    if (-not (Test-Path "$TempDir\$file")) {
        $MissingFiles += $file
    }
}

if ($MissingFiles.Count -gt 0) {
    Write-Host "错误：缺少必需文件: $($MissingFiles -join ', ')" -ForegroundColor Red
    exit 1
}

# 创建.skill包（实际上是一个zip文件）
$SkillPackage = "$OutputDir\$SkillName.skill"

# 使用.NET的ZipFile类创建zip
Add-Type -AssemblyName System.IO.Compression.FileSystem

if (Test-Path $SkillPackage) {
    Remove-Item $SkillPackage
}

[System.IO.Compression.ZipFile]::CreateFromDirectory($TempDir, $SkillPackage)

# 清理临时目录
Remove-Item -Recurse -Force $TempDir

Write-Host "✅ Skill打包成功!" -ForegroundColor Green
Write-Host "📁 文件位置: $SkillPackage" -ForegroundColor Cyan
Write-Host ""
Write-Host "下一步：使用以下命令安装skill:" -ForegroundColor Yellow
Write-Host "/plugin file install $SkillPackage" -ForegroundColor White
Write-Host ""
Write-Host "或者直接复制到插件目录:" -ForegroundColor Yellow
Write-Host "$env:USERPROFILE\.claude\plugins\local\" -ForegroundColor White
