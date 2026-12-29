import os, time, re, subprocess, sys, pyperclip

START_TAG = "<<<RUN>>>"
END_TAG = "<<<END>>>"
WORK_DIR = r"C:\Users\win11\Documents\ai-bot-python"

def run_code(code):
    os.makedirs(WORK_DIR, exist_ok=True)
    try:
        r = subprocess.run(code, shell=True, capture_output=True, text=True,
                           timeout=30, encoding="utf-8", errors="replace", cwd=WORK_DIR)
        out = (r.stdout or "") + (r.stderr or "")
        return out.strip() if out.strip() else "(بدون خروجی)"
    except Exception as e:
        return f"(خطا: {e})"

def main():
    print("ربات فعال شد ✅ پوشه:", WORK_DIR)
    print("متن راهنما در کلیپ‌بورد کپی شد.")
    pyperclip.copy("<<<RUN>>>\necho hello\n<<<END>>>")
    last = pyperclip.paste()
    pat = re.escape(START_TAG) + r"(.*?)" + re.escape(END_TAG)

    while True:
        try:
            cur = pyperclip.paste()
        except Exception:
            time.sleep(0.5)
            continue

        if cur and cur != last:
            last = cur
            ms = re.findall(pat, cur, re.DOTALL)
            if ms:
                res = []
                for c in ms:
                    c = c.strip()
                    if not c:
                        continue
                    print("▶ اجرا:", c)
                    o = run_code(c)
                    print("📤 خروجی:", o)
                    res.append(o)
                if res:
                    final = "\n".join(res)
                    pyperclip.copy(final)
                    last = final
                    print("✅ نتیجه در کلیپ‌بورد کپی شد.")
        time.sleep(0.5)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nمتوقف شد 👋")
        sys.exit(0)