# AWS S3 Static Website Setup — easystepkids.com

## Files to upload
- index.html
- privacy.html
- terms.html
- (any app screenshots you add later: screenshot1.png, screenshot2.png etc.)

## Step-by-step

### 1. Create the S3 bucket

1. Go to AWS Console → S3 → Create bucket
2. Bucket name: `easystepkids.com` (must match domain exactly)
3. Region: us-east-1 (closest to most users, cheapest for CloudFront)
4. Uncheck "Block all public access" → confirm
5. Leave everything else default → Create bucket

### 2. Enable static website hosting

1. Click the bucket → Properties tab
2. Scroll to "Static website hosting" → Edit
3. Enable → Hosting type: Host a static website
4. Index document: `index.html`
5. Error document: `index.html` (sends all 404s to homepage)
6. Save

Note the "Bucket website endpoint" URL — looks like:
`http://easystepkids.com.s3-website-us-east-1.amazonaws.com`

### 3. Set bucket policy (allow public read)

Go to bucket → Permissions → Bucket policy → paste this:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "PublicReadGetObject",
      "Effect": "Allow",
      "Principal": "*",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::easystepkids.com/*"
    }
  ]
}
```

### 4. Upload files

Option A — AWS Console:
- Drag all files into the bucket → Upload
- Make sure Content-Type is set correctly (AWS usually auto-detects)

Option B — AWS CLI (faster for updates):
```bash
aws s3 sync . s3://easystepkids.com --exclude "*.md" --exclude ".git/*"
```

### 5. Set up CloudFront (HTTPS + custom domain)

S3 website hosting is HTTP only. CloudFront adds HTTPS for free and is required
for the App Store privacy policy link (Apple requires HTTPS).

1. Go to CloudFront → Create distribution
2. Origin domain: paste the S3 website endpoint from step 2
   (use the website endpoint, NOT the bucket ARN)
3. Viewer protocol policy: Redirect HTTP to HTTPS
4. Alternate domain names (CNAMEs): `easystepkids.com` and `www.easystepkids.com`
5. Custom SSL certificate → Request certificate (ACM):
   - Domain: easystepkids.com
   - Add: *.easystepkids.com
   - Validation: DNS (easiest)
   - Add the CNAME records ACM shows you to your domain's DNS
   - Wait ~5 min for validation
6. Default root object: `index.html`
7. Create distribution

Note your CloudFront distribution domain: `xxxxxxxx.cloudfront.net`

### 6. Point your domain to CloudFront

In your domain registrar (wherever easystepkids.com is registered):

**If your registrar supports ALIAS/ANAME records (recommended):**
- ALIAS @ → xxxxxxxx.cloudfront.net
- ALIAS www → xxxxxxxx.cloudfront.net

**If not (most registrars), use Route 53:**
1. Create a hosted zone for easystepkids.com in Route 53
2. Update your registrar's nameservers to the 4 Route 53 NS values
3. In Route 53: A record → Alias → CloudFront distribution
4. CNAME: www → xxxxxxxx.cloudfront.net

DNS propagation: 5 min to 48 hrs (usually under 1 hr)

### 7. Test

- https://easystepkids.com → homepage
- https://easystepkids.com/privacy.html → privacy policy
- https://easystepkids.com/terms.html → terms of use
- http://easystepkids.com → should redirect to https

### Cost estimate

For a low-traffic landing page:
- S3 storage: < $0.01/month (3 HTML files = essentially free)
- S3 requests: < $0.01/month
- CloudFront: first 1TB/month free, then $0.0085/GB
- Route 53 hosted zone: $0.50/month (skip if registrar supports ALIAS)

**Total: ~$0.50–$1.00/month**

### Updating the site

After any change to the HTML files:
```bash
aws s3 sync . s3://easystepkids.com --exclude "*.md" --exclude ".git/*"
```

Then invalidate the CloudFront cache so changes appear immediately:
```bash
aws cloudfront create-invalidation \
  --distribution-id YOUR_DISTRIBUTION_ID \
  --paths "/*"
```

Or in the CloudFront console: Distributions → your dist → Invalidations → Create → `/*`

### Before App Store submission

Apple requires the privacy policy URL to:
- Be HTTPS (CloudFront handles this)
- Be publicly accessible without login
- Actually describe your data practices

Use: https://easystepkids.com/privacy.html

In App Store Connect → App Information → Privacy Policy URL → paste that URL.
