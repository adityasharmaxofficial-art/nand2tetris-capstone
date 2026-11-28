# GitHub Pe Project Kaise Daalen
## Step-by-Step Guide — Aditya Sharma | Roll: 2501010170

---

## Pehle yeh check karo

Tumhare Mac pe yeh hona chahiye:
- **Git** (Xcode Command Line Tools ke saath aata hai)
- **GitHub account** (github.com pe bana lo agar nahi hai)

---

## STEP 1 — Xcode Command Line Tools Install Karo (ek baar)

Terminal kholke yeh chalao:

```bash
xcode-select --install
```

Ek popup aayega — **"Install"** click karo. 5-10 minute lagenge.  
Install hone ke baad terminal mein check karo:

```bash
git --version
# Output: git version 2.x.x
```

---

## STEP 2 — GitHub Pe New Repository Banao

1. **github.com** kholke login karo
2. Right top pe **"+"** button → **"New repository"** click karo
3. Repository name daalo: `nand2tetris-capstone`
4. **Public** ya **Private** — apni marzi (university submission ke liye Private better)
5. **"Add a README file"** ko UNCHECK karo
6. **"Create repository"** click karo
7. Next page pe jo URL dikhega woh copy karo:  
   Example: `https://github.com/adityasharma/nand2tetris-capstone.git`

---

## STEP 3 — Git Configure Karo (ek baar)

```bash
git config --global user.name "Aditya Sharma"
git config --global user.email "tumhara@email.com"
```

> `tumhara@email.com` ki jagah woh email daalo jo GitHub pe registered hai.

---

## STEP 4 — Project Folder Ko Git Repo Banao

```bash
cd /Users/adityasharma/.gemini/antigravity/scratch/capstone

git init
git add .
git commit -m "Initial commit: Nand2Tetris Capstone - Make the Computer Draw a Box"
```

---

## STEP 5 — GitHub Remote Add Karo aur Push Karo

Apna GitHub username aur repo URL replace karo:

```bash
git remote add origin https://github.com/TUMHARA_USERNAME/nand2tetris-capstone.git
git branch -M main
git push -u origin main
```

> Pehli baar push karte waqt GitHub username aur password maangega.  
> Password ki jagah **Personal Access Token** use karo (neeche dekho).

---

## Personal Access Token Kaise Banao (password ki jagah)

1. github.com → Settings → Developer settings → Personal access tokens → **Tokens (classic)**
2. **"Generate new token"** click karo
3. Note: `capstone-upload`
4. Expiration: 30 days
5. Scopes: **repo** checkbox tick karo
6. **"Generate token"** → token copy karo (ek baar hi dikhega!)
7. Push karte waqt password ki jagah yeh token paste karo

---

## STEP 6 — Screenshots Add Karo

Pehle screenshots lo (neeche guide hai), phir:

```bash
cd /Users/adityasharma/.gemini/antigravity/scratch/capstone

# Screenshots folder mein apni PNG files daalo, phir:
git add screenshots/
git add report/Capstone_Report.md
git commit -m "Add screenshots and finalize report"
git push
```

---

## STEP 7 — Verify Karo

github.com pe apna repo kholke dekho — sab files honge:

```
nand2tetris-capstone/
├── README.md
├── HDL/
│   ├── CPU.hdl
│   ├── Memory.hdl
│   └── Computer.hdl
├── assembler/
│   ├── assembler.py
│   └── symbols.txt
├── programs/
│   ├── Box.asm  ← most important
│   ├── Box.hack
│   ├── Add.asm / .hack
│   ├── Max.asm / .hack
│   └── Rect.asm / .hack
├── tests/
│   └── test_results.md
├── screenshots/
│   ├── cpu_test_pass.png       ← tumhe add karna hai
│   ├── box_key_pressed.png     ← tumhe add karna hai
│   └── ...
└── report/
    ├── Capstone_Report.md
    └── Viva_Preparation.md
```

---

## Screenshots Kaise Lein (CPU Emulator)

### Pehle Nand2Tetris Download Karo

1. https://www.nand2tetris.org/software pe jao
2. **"Download the Nand2Tetris Software Suite"** download karo
3. Zip extract karo → `nand2tetris/` folder milega

### Hardware Simulator (HDL Tests ke liye)

```bash
# nand2tetris folder mein jao
cd ~/Downloads/nand2tetris/tools
bash HardwareSimulator.sh   # Mac pe
```

Steps:
1. **File → Load Chip** → apna `capstone/HDL/CPU.hdl` select karo
2. **File → Load Script** → `nand2tetris/projects/05/CPU.tst` select karo
3. **Run** button dabao
4. Sab green ✓ dikhne chahiye
5. **Screenshot lo** (Cmd + Shift + 4 on Mac)
6. Save as `cpu_test_pass.png`

### CPU Emulator (Box.hack ke liye)

```bash
bash CPUEmulator.sh
```

Steps:
1. **File → Load Program** → `capstone/programs/Box.hack` select karo
2. Speed slider → **Fast** mein set karo
3. **Run** button dabao
4. Screen panel scroll karo row 70 tak
5. **Koi bhi key keyboard pe dabao** — black box dikhega
6. Screenshot lo → save as `box_key_pressed.png`
7. Key chodo → box gayab → screenshot → `box_key_released.png`

---

## Sab Commands Ek Jagah (Quick Reference)

```bash
# 1. Project folder mein jao
cd /Users/adityasharma/.gemini/antigravity/scratch/capstone

# 2. Git init aur pehla commit
git init
git add .
git commit -m "Nand2Tetris Capstone: Make the Computer Draw a Box - Aditya Sharma 2501010170"

# 3. GitHub se connect karo (apna URL daalo)
git remote add origin https://github.com/TUMHARA_USERNAME/nand2tetris-capstone.git
git branch -M main
git push -u origin main

# 4. Screenshots add karne ke baad
git add screenshots/ report/
git commit -m "Add screenshots"
git push
```

---

## Agar Koi Problem Aaye

| Problem | Solution |
|---------|---------|
| `git: command not found` | `xcode-select --install` chalao |
| `Authentication failed` | Personal Access Token use karo (upar dekho) |
| `Repository not found` | GitHub URL check karo — username sahi hai? |
| Koi file missing | `git status` chalao — unstaged files dikhenge |
| Push reject | `git pull origin main --rebase` phir `git push` |
