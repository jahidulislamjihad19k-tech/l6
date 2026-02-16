# 🔐 Credentials System - Quick Guide

## ✅ What Changed?

Bot ekhon **credentials.txt** file theke UID ar Password read kore. Tumi code edit na kore easily change korte parbe!

---

## 🚀 Quick Setup

### 1. Check credentials.txt File
File already create kora ache with your credentials:
```
4509659995,ZIHAD_YE4EB_BY_SPIDEERIO_GAMING_8GZVM
```

### 2. Run Bot
```bash
python levelup.py
```

**Success Output:**
```
✅ Credentials loaded: UID 4509659995
🔄 Starting TCP Connections...
```

---

## 📝 Format

```
uid,password
```

**Example:**
```
4509659995,ZIHAD_YE4EB_BY_SPIDEERIO_GAMING_8GZVM
```

**Rules:**
- ✅ Comma separated
- ✅ No spaces
- ✅ Single line
- ❌ No quotes

---

## 🔄 How to Change

### Method 1: Edit File
```bash
# Open in notepad
notepad credentials.txt

# Change UID and password
4509659995,NEW_PASSWORD_HERE

# Save and restart bot
```

### Method 2: Command Line
```bash
# Windows
echo 4509659995,NEW_PASSWORD > credentials.txt

# Linux/Mac
echo "4509659995,NEW_PASSWORD" > credentials.txt
```

---

## 🔐 Security

### Important:
1. **Never share** credentials.txt
2. **Never commit** to Git (already in .gitignore)
3. **Backup** somewhere safe

### .gitignore
File already added to `.gitignore`:
```
credentials.txt
```

---

## 🐛 Troubleshooting

### Error: "credentials.txt file not found"
```bash
# Create file
echo 4509659995,YOUR_PASSWORD > credentials.txt
```

### Error: "Invalid format"
Check format:
```
uid,password  ← Correct
uid, password ← Wrong (space)
uid:password  ← Wrong (colon)
```

### Bot not starting
1. Check file exists: `dir credentials.txt`
2. Check format is correct
3. Check UID/password are valid

---

## 📂 Files

```
project/
├── credentials.txt           ← Your actual credentials (NEVER commit)
├── credentials.txt.example   ← Template file (safe to commit)
├── CREDENTIALS_GUIDE.md      ← Detailed guide
└── levelup.py               ← Bot (now reads from file)
```

---

## ✅ Benefits

Before:
```python
# Had to edit code
Uid , Pw = '4425782510','29A3EBE2B7568410A142480ACFBE4960FEE10096209D334F084D3912BED4F44D'
```

After:
```
# Just edit credentials.txt
4509659995,ZIHAD_YE4EB_BY_SPIDEERIO_GAMING_8GZVM
```

**Advantages:**
- ✅ No code editing needed
- ✅ Easy to change
- ✅ Secure (not in code)
- ✅ Can use .gitignore
- ✅ Multiple accounts possible

---

## 📚 Full Documentation

For detailed guide: **CREDENTIALS_GUIDE.md**

---

## 🎯 Quick Test

```bash
# 1. Check file exists
dir credentials.txt

# 2. View content (Windows)
type credentials.txt

# 3. Run bot
python levelup.py

# Expected output:
# ✅ Credentials loaded: UID 4509659995
```

---

**Status:** ✅ Working  
**Version:** 1.0  
**Security:** Protected by .gitignore
