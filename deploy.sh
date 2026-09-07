#!/bin/bash

# EasyStepKids S3 Deployment Script
# Builds, uploads to S3, and invalidates CloudFront

set -e

# Configuration
S3_BUCKET="easystepkids-website"
DISTRIBUTION_ID="E1234567890ABC"  # Replace with your CloudFront distribution ID
REGION="us-east-1"

echo "🚀 EasyStepKids Deployment Script"
echo "=================================="

# Step 1: Generate pages
echo ""
echo "📝 Step 1: Generating HTML pages..."
python3 build.py

if [ $? -ne 0 ]; then
    echo "❌ Build failed!"
    exit 1
fi

# Step 2: Check if S3 bucket exists
echo ""
echo "🔍 Step 2: Checking S3 bucket..."
if aws s3 ls "s3://${S3_BUCKET}" 2>/dev/null; then
    echo "✅ S3 bucket exists: s3://${S3_BUCKET}"
else
    echo "❌ S3 bucket not found: s3://${S3_BUCKET}"
    echo "   Create it with: aws s3 mb s3://${S3_BUCKET} --region ${REGION}"
    exit 1
fi

# Step 3: Upload to S3
echo ""
echo "📤 Step 3: Uploading to S3..."
aws s3 sync dist/ s3://${S3_BUCKET}/ \
    --region ${REGION} \
    --delete \
    --exclude ".git/*" \
    --exclude "node_modules/*" \
    --cache-control "max-age=3600" \
    --metadata-directive REPLACE

if [ $? -ne 0 ]; then
    echo "❌ S3 upload failed!"
    exit 1
fi

echo "✅ Files uploaded to S3"

# Step 4: Invalidate CloudFront (optional)
if [ ! -z "$DISTRIBUTION_ID" ] && [ "$DISTRIBUTION_ID" != "E1234567890ABC" ]; then
    echo ""
    echo "🔄 Step 4: Invalidating CloudFront cache..."
    aws cloudfront create-invalidation \
        --distribution-id ${DISTRIBUTION_ID} \
        --paths "/*" \
        --region ${REGION}
    
    if [ $? -eq 0 ]; then
        echo "✅ CloudFront cache invalidated"
    else
        echo "⚠️  CloudFront invalidation failed (but files are uploaded)"
    fi
else
    echo ""
    echo "⚠️  Step 4: CloudFront invalidation skipped"
    echo "   Set DISTRIBUTION_ID in this script to enable"
fi

# Step 5: Success message
echo ""
echo "✨ Deployment Complete!"
echo ""
echo "📊 Summary:"
echo "   ✅ Generated: 15 language pages"
echo "   ✅ Generated: sitemap.xml + robots.txt"
echo "   ✅ Uploaded: s3://${S3_BUCKET}"
if [ ! -z "$DISTRIBUTION_ID" ] && [ "$DISTRIBUTION_ID" != "E1234567890ABC" ]; then
    echo "   ✅ Invalidated: CloudFront distribution"
fi
echo ""
echo "🌐 Your site is live!"
echo ""
