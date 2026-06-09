# 📚 GITHUB SETUP GUIDE

## 🔑 Step 1: Create GitHub Repository

1. Go to https://github.com/new
2. Repository name: `ai-customer-support-agent`
3. Description: `An intelligent RAG-based chatbot using LangChain, FAISS, and Groq LLM for customer support`
4. Make it **Public** (for resume)
5. Don't add README, .gitignore, or license (we have them)
6. Click "Create repository"

## 📤 Step 2: Push to GitHub

### Option A: Using HTTPS (Recommended for first time)

```bash
cd c:\Projects\AI_Customer_Chat

# Add your GitHub repository
git remote add origin https://github.com/YOUR_USERNAME/ai-customer-support-agent.git

# Rename branch to main
git branch -M main

# Push code
git push -u origin main
```

When prompted:
- Username: Your GitHub username
- Password: Your GitHub personal access token (PAT)

**Don't have a PAT?**
1. Go to: https://github.com/settings/tokens
2. Click "Generate new token (classic)"
3. Check: `repo` scope
4. Generate and copy
5. Use as password

### Option B: Using SSH (More Secure)

**First time setup:**
```bash
# Generate SSH key
ssh-keygen -t rsa -b 4096 -f %USERPROFILE%\.ssh\github -N ""

# Add to SSH agent
Get-Service ssh-agent | Start-Service
ssh-add %USERPROFILE%\.ssh\github
```

**Add public key to GitHub:**
1. Copy content of: `%USERPROFILE%\.ssh\github.pub`
2. Go to: https://github.com/settings/ssh/new
3. Paste and save

**Push with SSH:**
```bash
cd c:\Projects\AI_Customer_Chat
git remote remove origin
git remote add origin git@github.com:YOUR_USERNAME/ai-customer-support-agent.git
git push -u origin main
```

## ✅ Verify Push

Check if files are on GitHub:
```bash
git remote -v  # Shows remote URL
```

Then visit: `https://github.com/YOUR_USERNAME/ai-customer-support-agent`

---

## 📝 Update README on GitHub

1. Open your repo on GitHub
2. Click edit README.md (pencil icon)
3. Add at the top:

```markdown
[![GitHub stars](https://img.shields.io/github/stars/YOUR_USERNAME/ai-customer-support-agent?style=social)](https://github.com/YOUR_USERNAME/ai-customer-support-agent)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![LangChain](https://img.shields.io/badge/LangChain-v0.1-green)](https://www.langchain.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.5+-red)](https://streamlit.io/)

```

4. Commit with message: "docs: Add badges to README"

---

## 🖼️ Add Screenshots to GitHub

1. Run the app locally: `streamlit run app.py`
2. Take screenshot of the chat interface
3. Save as `screenshot.png` in project root
4. Upload to GitHub or embed in README

---

## 🌟 Make It Stand Out

### Add to README Front:
```markdown
## 🎯 Live Demo
[Try it on Streamlit Cloud](https://share.streamlit.io) (Coming soon!)

## 📹 Video Demo
[Watch on YouTube](your_video_link)

## ⭐ Features at a Glance
- ✅ Instant customer support answers
- ✅ Free LLM (Groq)
- ✅ Fast vector search (FAISS)
- ✅ Customizable knowledge base
- ✅ Production-ready code
```

---

## 🚀 Deploy to Streamlit Cloud

### Step 1: Create `streamlit/secrets.toml`
```toml
GROQ_API_KEY = "your_actual_key"
```

### Step 2: Push to GitHub
```bash
git add streamlit/secrets.toml
git commit -m "chore: Add Streamlit secrets config"
git push
```

### Step 3: Deploy on Streamlit Cloud
1. Go to https://share.streamlit.io
2. Click "New app"
3. GitHub repo: `ai-customer-support-agent`
4. Branch: `main`
5. Main file path: `app.py`
6. Deploy!

---

## 📊 GitHub Stats to Track

After pushing:
- GitHub creates a stats page
- Track:
  - Stars ⭐
  - Forks 🔀
  - Issues 📝
  - Pull Requests 🔃

---

## 🤝 Make It Contribution-Friendly

Add to README:
```markdown
## Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create feature branch: `git checkout -b feature/amazing-feature`
3. Commit changes: `git commit -m 'Add amazing feature'`
4. Push: `git push origin feature/amazing-feature`
5. Open Pull Request

## License

MIT - See LICENSE file

## Support

Got questions? Open an issue on GitHub!
```

---

## 📋 Troubleshooting

**Issue: `fatal: remote origin already exists`**
```bash
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/ai-customer-support-agent.git
```

**Issue: Authentication fails**
- Verify your PAT has `repo` scope
- Or use SSH method above

**Issue: Files showing 0 bytes**
```bash
git status  # Check file sizes
git add --verbose .
git commit -m "fix: Re-add files"
git push
```

---

## 🏆 LinkedIn / Portfolio

Once on GitHub, add to your LinkedIn:

```
🚀 New Project: AI Customer Support Agent

An intelligent RAG-based chatbot built with:
✅ Python + LangChain
✅ FAISS vector search
✅ Groq (free) LLM
✅ Streamlit UI
✅ Production-ready code

Code: github.com/YOUR_USERNAME/ai-customer-support-agent

Key Technologies:
• Retrieval-Augmented Generation (RAG)
• Vector databases
• LLMs and embeddings
• Full-stack Python development

Perfect for:
• Portfolio projects
• Learning RAG systems
• Customer support automation

#AI #LangChain #Python #OpenSource
```

---

## ✨ Next Level: GitHub Pages

Create documentation site:

1. Enable GitHub Pages in settings
2. Source: main branch, /docs folder
3. Create `docs/index.html`:
```html
<!DOCTYPE html>
<html>
<head>
    <title>AI Customer Support Agent</title>
</head>
<body>
    <h1>AI Customer Support Agent</h1>
    <p>Visit the repository for source code.</p>
</body>
</html>
```

---

That's it! Your project is now on GitHub! 🎉
