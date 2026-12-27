# EasyStepKids Website - Complete Setup Guide

## 🎯 Overview

This guide walks you through setting up and deploying a multilingual, SEO-optimized website for EasyStepKids using Python and AWS S3.

### What You'll Get:
- ✅ 15 language-specific pages (auto-generated)
- ✅ SEO optimization (hreflang, canonical tags, structured data)
- ✅ Sitemap and robots.txt
- ✅ Global CDN via CloudFront
- ✅ HTTPS/SSL support

---

## Part 1: Local Setup (30 minutes)

### Step 1.1: Install Python

**macOS:**
```bash
brew install python3
python3 --version  # Should be 3.8+
```

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install python3 python3-pip
python3 --version
```

**Windows:**
- Download from [python.org](https://www.python.org/downloads/)
- Install with "Add Python to PATH" checked

### Step 1.2: Create Project Folder

```bash
mkdir easystepkids
cd easystepkids

# Create subfolder structure
mkdir -p data/languages
mkdir -p assets/{css,js,images}
mkdir templates
```

### Step 1.3: Copy Build Scripts

```bash
# Copy the main build script
cp build.py .
cp create_language_templates.py .
cp deploy.sh .
chmod +x build.sh deploy.sh
```

### Step 1.4: Create JSON Data Files

**Step 1.4a: Create data/categories.json**

```json
[
  {
    "id": "alphabet",
    "icon": "🔤",
    "color": ["#5B8AF5", "#3B6CF4"]
  },
  {
    "id": "numbers",
    "icon": "🔢",
    "color": ["#FF8C42", "#FF6B1A"]
  },
  {
    "id": "words",
    "icon": "📖",
    "color": ["#20c7c7", "#167f87"]
  },
  {
    "id": "colors",
    "icon": "🎨",
    "color": ["#ff3b68", "#c96b0f"]
  },
  {
    "id": "shapes",
    "icon": "⭐",
    "color": ["#7957e8", "#3e6e93"]
  },
  {
    "id": "days",
    "icon": "📅",
    "color": ["#f59e0b", "#d97706"]
  },
  {
    "id": "months",
    "icon": "🗓️",
    "color": ["#ec4899", "#c2185b"]
  },
  {
    "id": "freeDraw",
    "icon": "🖌️",
    "color": ["#14b8a6", "#0d9488"]
  }
]
```

**Step 1.4b: Auto-Generate Language Files**

```bash
python3 create_language_templates.py
```

This creates all language files:
- data/languages/en.json
- data/languages/hi.json
- data/languages/te.json
- ... (and 12 more)

You can now edit these files to customize translations!

### Step 1.5: Add Assets

Create minimal CSS file `assets/css/style.css`:

```css
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: 'Nunito', sans-serif;
  background-color: #f8f9fa;
  color: #333;
}

.navbar {
  background: white;
  padding: 1rem 2rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

.logo-text {
  font-size: 1.5rem;
  font-weight: bold;
}

.logo-text span {
  color: #1688f5;
}

.hero {
  background: linear-gradient(135deg, #5B8AF5 0%, #3B6CF4 100%);
  color: white;
  padding: 4rem 2rem;
  text-align: center;
}

.hero h1 {
  font-size: 2.5rem;
  margin-bottom: 1rem;
}

.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 2rem;
}

.categories-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1.5rem;
  margin: 2rem 0;
}

.category-card {
  background: white;
  border-radius: 12px;
  padding: 1.5rem;
  text-align: center;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
  transition: transform 0.2s;
}

.category-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 4px 12px rgba(0,0,0,0.15);
}

.category-icon {
  font-size: 3rem;
  margin-bottom: 1rem;
}

.category-card h3 {
  font-size: 1.25rem;
  margin-bottom: 0.5rem;
}

.category-card p {
  color: #666;
  font-size: 0.9rem;
}

footer {
  background: #333;
  color: white;
  padding: 3rem 2rem 1rem;
  margin-top: 3rem;
}

.footer-content {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 2rem;
  max-width: 1200px;
  margin: 0 auto;
}

.footer-section h4 {
  margin-bottom: 1rem;
}

.footer-section ul {
  list-style: none;
}

.footer-section a {
  color: #ccc;
  text-decoration: none;
}

.footer-section a:hover {
  color: white;
}
```

### Step 1.6: Build the Site

```bash
python3 build.py
```

**Expected Output:**
```
🚀 Starting EasyStepKids Build...

✅ Generated: English         (en)  → ./dist/index.html
✅ Generated: Hindi           (hi)  → ./dist/hi/index.html
✅ Generated: Telugu          (te)  → ./dist/te/index.html
... (15 languages total)

✅ Generated: sitemap.xml
✅ Generated: robots.txt

============================================================
📊 Build Summary:
   Generated: 15 pages
   Failed: 0
   Output: ./dist
============================================================
```

### Step 1.7: Test Locally

```bash
cd dist
python3 -m http.server 8000
```

Visit: `http://localhost:8000`

Check:
- [ ] English page loads
- [ ] Other languages load: `http://localhost:8000/hi/`
- [ ] Styles look good
- [ ] Links work
- [ ] Meta tags present (inspect page source)

---

## Part 2: AWS Setup (30 minutes)

### Step 2.1: Install AWS CLI

```bash
# macOS
brew install awscli

# Ubuntu/Debian
sudo apt-get install awscli

# Windows
# Download: https://aws.amazon.com/cli/

# Verify
aws --version
```

### Step 2.2: Configure AWS Credentials

```bash
aws configure
```

Provide:
- AWS Access Key ID: `AKIAIOSFODNN7EXAMPLE`
- AWS Secret Access Key: `wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY`
- Default region: `us-east-1`
- Default output format: `json`

### Step 2.3: Create S3 Bucket

```bash
aws s3 mb s3://easystepkids-website --region us-east-1
```

### Step 2.4: Enable Static Website Hosting

```bash
aws s3 website s3://easystepkids-website \
  --index-document index.html \
  --error-document 404.html
```

### Step 2.5: Set Bucket Policy (Public Access)

Create `bucket-policy.json`:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "PublicReadGetObject",
      "Effect": "Allow",
      "Principal": "*",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::easystepkids-website/*"
    }
  ]
}
```

Apply it:
```bash
aws s3api put-bucket-policy \
  --bucket easystepkids-website \
  --policy file://bucket-policy.json
```

### Step 2.6: Upload to S3

```bash
# From project root
aws s3 sync dist/ s3://easystepkids-website/ --delete
```

**Verify:**
```bash
aws s3 ls s3://easystepkids-website/ --recursive
```

---

## Part 3: CloudFront Setup (Optional but Recommended)

### Step 3.1: Create CloudFront Distribution

```bash
# Use AWS Console:
# 1. CloudFront → Distributions → Create
# 2. Origin: s3://easystepkids-website.s3.amazonaws.com
# 3. Viewer Protocol Policy: Redirect HTTP to HTTPS
# 4. Compress Objects Automatically: Yes
# 5. Create
```

Or use AWS CLI with config file.

### Step 3.2: Add SSL Certificate

```bash
# In CloudFront distribution:
# 1. Request SSL certificate via ACM
# 2. Validate domain ownership
# 3. Attach to distribution
```

### Step 3.3: Map Custom Domain (Route 53)

```bash
# Create ALIAS record pointing to CloudFront
# Domain: easystepkids.com
# Type: A (IPv4)
# Target: CloudFront distribution DNS name
```

---

## Part 4: SEO Setup (15 minutes)

### Step 4.1: Google Search Console

1. Go to [Google Search Console](https://search.google.com/search-console)
2. Add property: `https://easystepkids.com`
3. Verify ownership (DNS or HTML file)
4. Submit sitemap: `https://easystepkids.com/sitemap.xml`

### Step 4.2: Google Analytics

1. Go to [Google Analytics](https://analytics.google.com)
2. Create property
3. Copy measurement ID (G-XXXXXXXXXX)
4. Update in `build.py`:
   ```python
   CONFIG = {
       'google_analytics_id': 'G-XXXXXXXXXX',  # Your ID
   }
   ```
5. Rebuild: `python3 build.py`
6. Deploy: `bash deploy.sh`

### Step 4.3: Monitor Indexing

```bash
# Check how many pages are indexed
curl -s "https://www.google.com/search?q=site:easystepkids.com" | grep "About"

# Submit specific pages
curl -X POST "https://www.google.com/ping?sitemap=https://easystepkids.com/sitemap.xml"
```

---

## Part 5: Automated Deployment

### Step 5.1: Setup Deploy Script

Edit `deploy.sh`:

```bash
S3_BUCKET="easystepkids-website"
DISTRIBUTION_ID="E1234567890ABC"  # Get from CloudFront
REGION="us-east-1"
```

Get your CloudFront distribution ID:
```bash
aws cloudfront list-distributions | grep Id
```

### Step 5.2: Deploy with One Command

```bash
bash deploy.sh
```

This:
1. ✅ Generates all pages
2. ✅ Uploads to S3
3. ✅ Invalidates CloudFront cache
4. ✅ Reports summary

---

## Part 6: Content Updates

### Making Changes

```
1. Edit data/languages/en.json (or other language)
   ↓
2. Run: python3 build.py
   ↓
3. Review in dist/
   ↓
4. Deploy: bash deploy.sh
```

**Example: Update Hindi content**

`data/languages/hi.json`:
```json
{
  "categoriesTitle": "नया शीर्षक",
  "categories": { ... }
}
```

Then:
```bash
python3 build.py  # Regenerate
bash deploy.sh    # Deploy
```

---

## Part 7: Monitoring

### Check Rankings

```bash
# Search Console
# Monitor in: https://search.google.com/search-console

# Analytics
# View in: https://analytics.google.com

# Check indexing
curl "https://www.google.com/search?q=site:easystepkids.com"
```

### Monitor Performance

```bash
# CloudFront metrics
aws cloudfront get-distribution-statistics \
  --id E1234567890ABC

# S3 metrics (AWS Console)
# CloudWatch → S3 requests
```

---

## Part 8: Troubleshooting

### Pages not indexing?

```bash
# 1. Check sitemap
curl https://easystepkids.com/sitemap.xml

# 2. Check robots.txt
curl https://easystepkids.com/robots.txt

# 3. Manually request indexing in Search Console
```

### 404 errors?

```bash
# Check if files uploaded
aws s3 ls s3://easystepkids-website/ --recursive

# Check bucket policy
aws s3api get-bucket-policy --bucket easystepkids-website
```

### CloudFront cache issues?

```bash
# Manually invalidate
aws cloudfront create-invalidation \
  --distribution-id E1234567890ABC \
  --paths "/*"

# Wait 5 minutes for invalidation to complete
```

---

## Quick Reference

### Common Commands

```bash
# Build locally
python3 build.py

# Test locally
cd dist && python3 -m http.server 8000

# Deploy to S3
aws s3 sync dist/ s3://easystepkids-website/ --delete

# Deploy everything (build + S3 + CloudFront)
bash deploy.sh

# Check S3 contents
aws s3 ls s3://easystepkids-website/ --recursive

# Invalidate CloudFront
aws cloudfront create-invalidation --distribution-id E1234567890ABC --paths "/*"
```

---

## Timeline to Launch

| Step | Time | Task |
|------|------|------|
| 1 | 5 min | Install Python + Git clone |
| 2 | 5 min | Run build script |
| 3 | 5 min | Test locally |
| 4 | 10 min | Setup AWS S3 |
| 5 | 10 min | Upload to S3 |
| 6 | 5 min | Setup CloudFront |
| 7 | 5 min | Point domain (Route 53) |
| 8 | 5 min | Submit to Google |
| **Total** | **50 min** | **Live!** |

---

## Estimated Costs

### AWS Pricing (Monthly)

| Service | Estimated Cost |
|---------|--------|
| S3 Storage (100 MB) | ~$0.02 |
| S3 Data Transfer (1 GB) | ~$0.09 |
| CloudFront (1 GB) | ~$0.085 |
| **Total** | **~$0.20/month** |

*Very cheap for unlimited traffic through CloudFront!*

---

## Support Resources

- [AWS Documentation](https://docs.aws.amazon.com/)
- [Google Search Console Help](https://support.google.com/webmasters/)
- [Python Documentation](https://docs.python.org/3/)
- [JSON Schema Validator](https://validator.schema.org/)
- [hreflang Validator](https://www.semrush.com/hreflang-checker/)

---

## ✨ You're Ready!

Your multilingual, SEO-optimized website is ready to launch. Questions? Check the troubleshooting section or review the JSON files.

**Happy deploying!** 🚀

branch
