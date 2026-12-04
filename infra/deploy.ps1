<#
.SYNOPSIS
  Deploys AtlasQuest World Explorer to AWS (S3 + CloudFront OAC + EventBridge + Lambda).

.DESCRIPTION
  1. Deploys the SAM/CloudFormation stack defined in infra/template.yaml.
  2. Syncs static frontend files (web/) to the private S3 bucket with cost-smart Cache-Control headers.
  3. Creates one CloudFront wildcard invalidation so updates appear immediately.
  4. Optionally invokes the scheduled refresh Lambda immediately to test end-to-end live refresh.

.EXAMPLE
  .\infra\deploy.ps1 -StackName atlasquest-world-explorer -Region us-east-1
#>

[CmdletBinding()]
param(
    [string]$StackName = "atlasquest-world-explorer",
    [string]$Region = "us-east-1",
    [string]$DomainName = "geography.klopot.tech",
    [string]$HostedZoneName = "klopot.tech",
    [string]$HostedZoneId = "",
    [switch]$TriggerInitialRefresh
)

$ErrorActionPreference = "Stop"
$RepoRoot = Resolve-Path (Join-Path $PSScriptRoot "..")
$InfraDir = Join-Path $RepoRoot "infra"
$WebDir   = Join-Path $RepoRoot "web"

if (-not $HostedZoneId -and $DomainName) {
    Write-Host "==> Looking up Route 53 Hosted Zone ID for $HostedZoneName..." -ForegroundColor Cyan
    $RawZone = aws route53 list-hosted-zones-by-name `
        --dns-name "$HostedZoneName." `
        --query "HostedZones[?Name=='$HostedZoneName.'].Id | [0]" `
        --output text
    if ($RawZone -and $RawZone -ne "None") {
        $HostedZoneId = $RawZone -replace "^/hostedzone/", ""
        Write-Host "    Found HostedZoneId: $HostedZoneId"
    }
}

Write-Host "==> [1/4] Building & deploying AWS SAM stack ($StackName in $Region)..." -ForegroundColor Cyan
Push-Location $InfraDir
try {
    sam build --template-file template.yaml
    sam deploy `
        --stack-name $StackName `
        --region $Region `
        --resolve-s3 `
        --capabilities CAPABILITY_IAM `
        --no-fail-on-empty-changeset `
        --parameter-overrides "ProjectName=$StackName" "DomainName=$DomainName" "HostedZoneId=$HostedZoneId"
} finally {
    Pop-Location
}

Write-Host "==> [2/4] Reading stack outputs..." -ForegroundColor Cyan
$OutputsJson = aws cloudformation describe-stacks `
    --stack-name $StackName `
    --region $Region `
    --query "Stacks[0].Outputs" `
    --output json | ConvertFrom-Json

$BucketName     = ($OutputsJson | Where-Object { $_.OutputKey -eq "WebBucketName" }).OutputValue
$DistributionId = ($OutputsJson | Where-Object { $_.OutputKey -eq "CloudFrontDistributionId" }).OutputValue
$WebsiteUrl     = ($OutputsJson | Where-Object { $_.OutputKey -eq "WebsiteURL" }).OutputValue
$RefreshFnName  = ($OutputsJson | Where-Object { $_.OutputKey -eq "RefreshFunctionName" }).OutputValue

Write-Host "    S3 Bucket:      $BucketName"
Write-Host "    CloudFront ID:  $DistributionId"
Write-Host "    Lambda Fn:      $RefreshFnName"

Write-Host "==> [3/4] Syncing static frontend assets to s3://$BucketName ..." -ForegroundColor Cyan
# Upload vendor/, styles/, js/, world-50m.topojson with long immutable-style caching
aws s3 sync $WebDir "s3://$BucketName/" `
    --region $Region `
    --delete `
    --exclude "index.html" `
    --exclude "data/*" `
    --cache-control "public, max-age=604800, s-maxage=2592000"

# Upload index.html with short browser TTL so UI updates roll out cleanly
aws s3 cp (Join-Path $WebDir "index.html") "s3://$BucketName/index.html" `
    --region $Region `
    --content-type "text/html; charset=utf-8" `
    --cache-control "public, max-age=300, s-maxage=3600"

# Upload pre-generated /data/ JSON shards (Lambda keeps these refreshed on schedule)
aws s3 sync (Join-Path $WebDir "data") "s3://$BucketName/data" `
    --region $Region `
    --cache-control "public, max-age=86400, s-maxage=604800"

Write-Host "==> [4/4] Invalidating CloudFront cache (1 wildcard path)..." -ForegroundColor Cyan
aws cloudfront create-invalidation `
    --distribution-id $DistributionId `
    --paths "/*" | Out-Null

if ($TriggerInitialRefresh) {
    Write-Host "==> Triggering live AWS Lambda data refresh test..." -ForegroundColor Yellow
    aws lambda invoke `
        --function-name $RefreshFnName `
        --region $Region `
        (Join-Path $env:TEMP "atlasquest_refresh_out.json")
    Get-Content (Join-Path $env:TEMP "atlasquest_refresh_out.json")
}

Write-Host "`nDeployment complete! Open your app at:" -ForegroundColor Green
Write-Host "  $WebsiteUrl" -ForegroundColor White
