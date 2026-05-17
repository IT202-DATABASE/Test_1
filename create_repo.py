import subprocess
import argparse
from pathlib import Path

ORG_NAME = "IT202-DATABASE"

def run(cmd):
    print(">", " ".join(cmd))
    subprocess.run(cmd, check=True)

parser = argparse.ArgumentParser(description="Tạo GitHub repo và push code tự động.")

parser.add_argument("name", help="Tên repository")
parser.add_argument("-p", "--private", action="store_true", help="Tạo repo private")
parser.add_argument("-d", "--desc", default="", help="Mô tả repo")
parser.add_argument("-m", "--message", default="Initial commit", help="Commit message")
parser.add_argument("--no-push", action="store_true", help="Chỉ tạo repo, không push code")

args = parser.parse_args()

repo_name = f"{ORG_NAME}/{args.name}"
visibility = "--private" if args.private else "--public"

# 1. Tạo GitHub repo rỗng, không README
run([
    "gh", "repo", "create",
    repo_name,
    visibility
] + (["--description", args.desc] if args.desc else []))

# 2. Nếu chỉ muốn tạo repo thì dừng
if args.no_push:
    print(f"\nĐã tạo repository: {repo_name}")
    exit()

project_dir = Path.cwd()

# 3. Khởi tạo git nếu chưa có
if not (project_dir / ".git").exists():
    run(["git", "init"])

# 4. Chuyển branch về main
run(["git", "branch", "-M", "main"])

# 5. Add toàn bộ file
run(["git", "add", "."])

# 6. Commit
try:
    run(["git", "commit", "-m", args.message])
except subprocess.CalledProcessError:
    print("\nKhông có thay đổi mới để commit, bỏ qua bước commit.")

# 7. Gắn remote origin
remote_url = f"https://github.com/{repo_name}.git"

try:
    run(["git", "remote", "add", "origin", remote_url])
except subprocess.CalledProcessError:
    run(["git", "remote", "set-url", "origin", remote_url])

# 8. Push code
run(["git", "push", "-u", "origin", "main"])

print(f"\nHoàn tất: https://github.com/{repo_name}")