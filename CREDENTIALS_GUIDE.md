# 🔐 Credentials Setup Guide

## 📝 Overview

Bot ekhon `credentials.txt` file theke UID ar Password read kore. Tumi easily change korte parbe without code edit kora.

---

## 🚀 Setup

### Step 1: Create credentials.txt

File already create kora ache. Tumi just edit koro:

```
credentials.txt
```

### Step 2: Format

File er format hobe:
```
uid,password
```

**Example:**
```
4509659995,ZIHAD_YE4EB_BY_SPIDEERIO_GAMING_8GZVM
```

**Important:**
- ✅ Comma (`,`) diye separate koro
- ✅ No spaces before/after comma
- ✅ Single line only
- ❌ No extra lines
- ❌ No quotes

---

## ✅ Valid Examples

```
4509659995,ZIHAD_YE4EB_BY_SPIDEERIO_GAMING_8GZVM
```

```
1234567890,YOUR_PASSWORD_HERE
```

```
9876543210,ABCD1234EFGH5678
```

---

## ❌ Invalid Examples

```
4509659995 , ZIHAD_YE4EB_BY_SPIDEERIO_GAMING_8GZVM
(spaces around comma - WRONG)
```

```
uid: 4509659995
password: ZIHAD_YE4EB_BY_SPIDEERIO_GAMING_8GZVM
(wrong format - WRONG)
```

```
"4509659995","ZIHAD_YE4EB_BY_SPIDEERIO_GAMING_8GZVM"
(quotes - WRONG)
```

---

## 🔄 How to Change Credentials

### Method 1: Edit File Directly
1. Open `credentials.txt` in notepad
2. Change UID and password
3. Save file
4. Restart bot

### Method 2: Replace File
1. Delete old `credentials.txt`
2. Create new `credentials.txt`
3. Add your credentials
4. Save and restart bot

---

## 🧪 Testing

After creating/editing `credentials.txt`, run bot:

```bash
python levelup.py
```

**Success Output:**
```
✅ Credentials loaded: UID 4509659995
🔄 Starting TCP Connections...
📡 Connecting to Free Fire servers...
```

**Error Output:**
```
❌ credentials.txt file not found!
📝 Create credentials.txt with format: uid,password
```

---

## 🔐 Security Tips

1. **Never share** your credentials.txt file
2. **Add to .gitignore** if using Git:
   ```
   credentials.txt
   ```
3. **Backup** your credentials somewhere safe
4. **Don't commit** to public repositories

---

## 📂 File Location

```
project/
├── levelup.py
├── credentials.txt  ← Your credentials here
├── bot_api.py
└── ...
```

---

## 🐛 Troubleshooting

### Problem: "credentials.txt file not found"
**Solution:**
```bash
# Create the file
echo 4509659995,YOUR_PASSWORD > credentials.txt
```

### Problem: "Invalid format in credentials.txt"
**Solution:**
- Check format: `uid,password`
- No spaces around comma
- Single line only

### Problem: Bot not starting
**Solution:**
1. Check credentials.txt exists
2. Check format is correct
3. Check UID and password are valid
4. Try running: `python levelup.py`

---

## 📝 Template

Copy this template to `credentials.txt`:

```
YOUR_UID_HERE,YOUR_PASSWORD_HERE
```

Replace:
- `YOUR_UID_HERE` with your actual UID
- `YOUR_PASSWORD_HERE` with your actual password

---

## 🎯 Multiple Accounts (Future)

Currently supports single account. For multiple accounts, you can:

1. Create multiple credential files:
   - `credentials1.txt`
   - `credentials2.txt`
   - `credentials3.txt`

2. Modify code to read from specific file

---

## ✅ Quick Checklist

- [ ] Created `credentials.txt` file
- [ ] Added UID and password in correct format
- [ ] No spaces around comma
- [ ] Single line only
- [ ] Saved file
- [ ] Tested by running bot

---

## 📞 Support

If you have issues:
1. Check format is exactly: `uid,password`
2. Check file is named exactly: `credentials.txt`
3. Check file is in same folder as `levelup.py`
4. Join Telegram: https://t.me/+_12rhVJU7yxkOWE1

---

**Status:** ✅ Ready to Use  
**Version:** 1.0
