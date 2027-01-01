"""Runs on a GitHub runner: turns an order folder (dong_don.py) into GitHub Releases of this repository.

  python3 -I phat_hanh.py <order folder> kiem|nhap|cong-khai|xoa-nhap|go-cua

It holds no signing key and signs nothing: every byte was signed and hashed before it got here. A person starts it with
the "Phát hành" button. Every step can be run again; what is already right on GitHub is left alone.
"""
import hashlib
import http.client
import json
import os
from pathlib import Path
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

API = os.environ.get("GITHUB_API_URL", "https://api.github.com")
WEB = os.environ.get("GITHUB_SERVER_URL", "https://github.com")
PAUSE = float(os.environ.get("PHAT_HANH_NGHI", "5"))
BLOCK = 1 << 22
STEPS = ("kiem", "nhap", "cong-khai", "xoa-nhap", "go-cua")


class Stop(Exception):
    """Why nothing more was done, in the words of the person who pressed the button."""


def say(text):
    print(text, flush=True)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as file:
            file.write(text + "\n\n")


def sha256(path):
    with open(path, "rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


class GitHub:
    def __init__(self, repo, token):
        self.repo, self.token = repo, token

    def headers(self, **more):
        return {"Authorization": f"Bearer {self.token}", "Accept": "application/vnd.github+json",
                "User-Agent": "lumio-phat-hanh", "X-GitHub-Api-Version": "2022-11-28", **more}

    def call(self, method, path, body=None):
        request = urllib.request.Request(f"{API}/repos/{self.repo}{path}", method=method, headers=self.headers(),
                                         data=None if body is None else json.dumps(body).encode())
        # Only reads are repeated blindly: a create that timed out may still have happened.
        for attempt in range(4 if method == "GET" else 1):
            try:
                with urllib.request.urlopen(request, timeout=120) as answer:
                    data = answer.read()
                return json.loads(data) if data else None
            except urllib.error.HTTPError as error:
                text = error.read().decode("utf-8", "replace")[:300]
                if error.code < 500 or method != "GET" or attempt == 3:
                    raise Stop(f"GitHub từ chối {method} {path}: {error.code} {text}") from error
            except OSError as error:
                if method != "GET" or attempt == 3:
                    raise Stop(f"Không nối được GitHub ({method} {path}): {error}. Chạy lại để làm tiếp.") from error
            time.sleep(PAUSE)

    def release(self, tag):
        """The one release with this tag, drafts included (only the list shows those), or None."""
        found, page = [], 1
        while True:
            rows = self.call("GET", f"/releases?per_page=100&page={page}")
            found += [row for row in rows if row["tag_name"] == tag]
            if len(rows) < 100:
                break
            page += 1
        if len(found) > 1:
            raise Stop(f"GitHub đang có {len(found)} bản cùng tên {tag}. Xóa bản nháp thừa rồi chạy lại.")
        return found[0] if found else None

    def latest(self):
        try:
            return self.call("GET", "/releases/latest")["tag_name"]
        except Stop as error:
            if " 404 " in str(error):
                return None
            raise

    def upload(self, release, path, name):
        url = urllib.parse.urlsplit(release["upload_url"].split("{")[0] + "?name=" + urllib.parse.quote(name))
        kind = http.client.HTTPSConnection if url.scheme == "https" else http.client.HTTPConnection
        connection = kind(url.netloc, timeout=900)
        try:
            with open(path, "rb") as file:
                connection.request("POST", f"{url.path}?{url.query}", body=file, headers=self.headers(
                    **{"Content-Type": "application/octet-stream", "Content-Length": str(path.stat().st_size)}))
            answer = connection.getresponse()
            text = answer.read().decode("utf-8", "replace")
            if answer.status in (403, 429):     # too many uploads in a short time: GitHub asks to slow down
                time.sleep(PAUSE * 12)
            if answer.status != 201:
                raise OSError(f"{answer.status} {text[:200]}")
            return json.loads(text)
        finally:
            connection.close()


class Order:
    def __init__(self, folder, repo):
        self.folder = Path(folder).resolve()
        try:
            order = json.loads((self.folder / "don.json").read_text(encoding="utf-8"))
        except FileNotFoundError:
            raise Stop("Nhánh này không có gói phát hành (thiếu don.json). Kiểm lại tên nhánh.") from None
        if order.get("schema") != 1 or order["kho"].lower() != repo.lower():
            raise Stop(f"Gói này dành cho kho {order.get('kho')}, không phải {repo}.")
        self.atom_max, self.trial, self.releases = order.get("atom_max"), order.get("thu"), order["ban"]
        tags = [release["tag"] for release in self.releases]
        if not tags or len(set(tags)) != len(tags) or sum(r["kieu"] == "latest" for r in self.releases) > 1:
            raise Stop("don.json trống, trùng thẻ, hoặc có hơn một bản Latest.")
        for release in self.releases:
            if release["kieu"] not in ("latest", "normal", "prerelease"):
                raise Stop(f"Kiểu bản lạ ở {release['tag']}: {release['kieu']}")
            if sha256(self.path(release["ghi_chu"])) != release["ghi_chu_sha"]:
                raise Stop(f"Ghi chú của {release['tag']} bị sửa sau khi đóng gói.")

    def path(self, name):
        path = (self.folder / name).resolve()
        if not path.is_relative_to(self.folder) or not path.is_file():
            raise Stop(f"Gói thiếu tệp {name}.")
        return path

    def joined(self, parts):
        for part in parts:
            with open(self.path(part), "rb") as file:
                while block := file.read(BLOCK):
                    yield block

    def build(self, repo, item, work):
        """The finished file, made from its parts and, for a ROM, from the older ROM this repository already publishes."""
        out = work / item["ten"]
        if "goc" in item:
            base = work / ("goc-" + item["goc"]["ten"])
            self.download(repo, item["goc"], base)
            small = work / "noi.bin"
            self.write(small, self.joined(item["phan"]))
            with open(base, "rb") as old, open(small, "rb") as new:
                self.write(out, self.spliced(item["doan"], old, new))
            base.unlink()
            small.unlink()
        else:
            self.write(out, self.joined(item["phan"]))
        if out.stat().st_size != item["co"] or sha256(out) != item["sha"]:
            raise Stop(f"{item['ten']} ghép ra không đúng mã SHA-256. Chưa đưa gì sai lên GitHub; đóng gói lại.")
        return out

    @staticmethod
    def write(path, blocks):
        with open(path, "wb") as file:
            for block in blocks:
                file.write(block)

    @staticmethod
    def spliced(pieces, old, new):
        """`doan` of noi.py: [offset in the old ROM, length], or [-1, length] for the next bytes of the small file."""
        for offset, left in pieces:
            source = new if offset < 0 else old
            if offset >= 0:
                old.seek(offset)
            while left:
                block = source.read(min(left, BLOCK))
                if not block:
                    raise Stop("Gói ghép thiếu dữ liệu.")
                left -= len(block)
                yield block

    @staticmethod
    def download(repo, base, path):
        url = f"{WEB}/{repo}/releases/download/{urllib.parse.quote(base['tag'])}/{urllib.parse.quote(base['ten'])}"
        for attempt in range(1, 5):
            try:
                with urllib.request.urlopen(url, timeout=300) as answer, open(path, "wb") as file:
                    while block := answer.read(BLOCK):
                        file.write(block)
                if path.stat().st_size == base["co"] and sha256(path) == base["sha"]:
                    return
                problem = "sai mã SHA-256"
            except OSError as error:
                problem = str(error)
            say(f"Tải {base['ten']} lần {attempt}: {problem}")
            time.sleep(PAUSE)
        raise Stop(f"Không tải được {base['ten']} từ bản {base['tag']}. Chạy lại sau.")


def state(release, item):
    """dung: right on GitHub; do: a broken upload; khac: another file under this name; chua: not there."""
    row = next((a for a in (release or {}).get("assets", ()) if a["name"] == item["ten"]), None)
    if row is None:
        return "chua", None
    if row["state"] != "uploaded":
        return "do", row
    return ("dung" if row.get("digest") == f"sha256:{item['sha']}" else "khac"), row


def strangers(release, wanted):
    names = {item["ten"] for item in wanted["tep"]}
    return [asset["name"] for asset in release["assets"] if asset["name"] not in names]


def put(hub, order, release, item, work):
    """Brings one file onto GitHub. `release` is kept up to date here: a theme set has 357 files, and the token of a
    workflow may ask GitHub only 1,000 things an hour."""
    for attempt in range(1, 5):
        now, row = state(release, item)
        if now == "dung":
            return
        if now == "khac" and not release["draft"]:
            raise Stop(f"{release['tag_name']} đã công khai mà {item['ten']} khác gói này. Không ghi đè bản công khai.")
        if row:
            hub.call("DELETE", f"/releases/assets/{row['id']}")
            release["assets"].remove(row)
        path = order.build(hub.repo, item, work)
        try:
            release["assets"].append(hub.upload(release, path, item["ten"]))
            say(f"- đã tải lên {item['ten']} ({item['co'] / 1e6:.1f} MB)")
        except OSError as error:
            say(f"- {item['ten']}, lần {attempt} chưa được: {error}")
            time.sleep(PAUSE)
        finally:
            path.unlink()
        if state(release, item)[0] != "dung":
            release["assets"] = hub.call("GET", f"/releases/{release['id']}")["assets"]
    if state(release, item)[0] != "dung":
        raise Stop(f"Không tải được {item['ten']} sau 4 lần. Chạy lại để làm tiếp.")


def check(hub, order, work):
    for wanted in order.releases:
        release = hub.release(wanted["tag"])
        say(f"### {wanted['tag']}: " + ("chưa có trên GitHub" if not release else
                                       "đang là bản nháp" if release["draft"] else "đã công khai"))
        for item in wanted["tep"]:
            order.build(hub.repo, item, work).unlink()
            say(f"- {item['ten']}: gói đúng mã SHA-256, trên GitHub: " +
                {"dung": "đã có, đúng", "chua": "chưa có", "do": "tải dở", "khac": "KHÁC gói này"}[state(release, item)[0]])
    say("**Kiểm đạt. Chưa đổi gì trên GitHub.**")


def draft(hub, order, work):
    for wanted in order.releases:
        say(f"### {wanted['tag']}")
        if wanted.get("them"):
            say("- thêm vào bản đã công khai: để tới bước cong-khai")
            continue
        release = hub.release(wanted["tag"])
        if not release:
            hub.call("POST", "/releases", dict(tag_name=wanted["tag"], target_commitish="main", name=wanted["ten"], draft=True,
                                               body=order.path(wanted["ghi_chu"]).read_text(encoding="utf-8")))
            for _ in range(10):     # the list lags behind a create by a moment
                release = hub.release(wanted["tag"])
                if release:
                    break
                time.sleep(PAUSE)
            else:
                raise Stop("Đã tạo bản nháp nhưng chưa đọc lại được. Chạy lại.")
        if strangers(release, wanted):
            raise Stop(f"Bản {wanted['tag']} trên GitHub có tệp lạ: {', '.join(strangers(release, wanted))}.")
        for item in sorted(wanted["tep"], key=lambda one: bool(one.get("cua"))):
            put(hub, order, release, item, work)
        say(f"- đủ {len(wanted['tep'])} tệp, GitHub báo đúng mã từng tệp")


def publish(hub, order, work):
    was_latest = hub.latest()
    for wanted in order.releases:   # refuse before anything becomes visible
        if wanted.get("them"):
            release = hub.release(wanted["tag"])
            if not release or release["draft"]:
                raise Stop(f"{wanted['tag']} chưa công khai nên chưa thêm tệp vào được.")
    draft(hub, order, work)
    # Latest goes last: LumioFlasher and the stable channel read releases/latest.
    for wanted in sorted(order.releases, key=lambda one: (one["kieu"] == "latest", bool(one.get("them")))):
        release = hub.release(wanted["tag"])
        latest = "true" if wanted["kieu"] == "latest" or (wanted.get("them") and was_latest == wanted["tag"]) else "false"
        if wanted.get("them"):
            for item in wanted["tep"]:
                if not item.get("cua"):
                    put(hub, order, release, item, work)
            hub.call("PATCH", f"/releases/{release['id']}", dict(
                body=order.path(wanted["ghi_chu"]).read_text(encoding="utf-8"), make_latest=latest))
            for item in wanted["tep"]:      # the files that open the door to customers, in the order given
                if item.get("cua"):
                    put(hub, order, release, item, work)
        elif release["draft"]:
            hub.call("PATCH", f"/releases/{release['id']}", dict(
                draft=False, prerelease=wanted["kieu"] == "prerelease", make_latest=latest))
        release = hub.release(wanted["tag"])
        if release["draft"] or any(state(release, item)[0] != "dung" for item in wanted["tep"]):
            raise Stop(f"{wanted['tag']} chưa đủ trên GitHub. Chạy lại.")
        say(f"**Đã công khai {WEB}/{hub.repo}/releases/tag/{wanted['tag']}**")
    expected = next((one["tag"] for one in order.releases if one["kieu"] == "latest"), was_latest)
    if hub.latest() != expected:
        raise Stop(f"Latest đang là {hub.latest()}, đáng lẽ là {expected}. Báo Claude ngay.")
    if order.atom_max:
        with urllib.request.urlopen(f"{WEB}/{hub.repo}/releases.atom", timeout=120) as answer:
            size = len(answer.read())
        say(f"releases.atom {size} byte, trần {order.atom_max}")
        if size >= order.atom_max:
            raise Stop("releases.atom quá dài, máy chạy bản cũ không đọc được. Báo Claude ngay.")


def discard(hub, order, _work):
    for wanted in order.releases:
        release = hub.release(wanted["tag"])
        if not release or not release["draft"]:
            say(f"- {wanted['tag']}: " + ("không có" if not release else "đã công khai, không đụng"))
        elif strangers(release, wanted):
            raise Stop(f"Bản nháp {wanted['tag']} có tệp không thuộc gói này. Không xóa.")
        else:
            hub.call("DELETE", f"/releases/{release['id']}")
            say(f"- {wanted['tag']}: đã xóa bản nháp")


def close_door(hub, order, _work):
    """Emergency: customers stop seeing the update. The packages and the cable release stay."""
    for wanted in order.releases:
        release = hub.release(wanted["tag"])
        for item in reversed([one for one in wanted["tep"] if one.get("cua")]):
            row = state(release, item)[1]
            if row:
                hub.call("DELETE", f"/releases/assets/{row['id']}")
            say(f"- {wanted['tag']}: " + (f"đã gỡ {item['ten']}" if row else f"{item['ten']} vốn không có"))


def main(folder, step):
    sys.stdout.reconfigure(encoding="utf-8")
    if step not in STEPS:
        raise Stop(f"Không có bước {step}.")
    repo = os.environ["GITHUB_REPOSITORY"]
    hub, order = GitHub(repo, os.environ["GH_TOKEN"]), Order(folder, repo)
    if order.trial and step == "cong-khai":
        raise Stop("Đây là gói thử, không công khai được.")
    work = Path(os.environ["RUNNER_TEMP"]) / "phat-hanh"
    work.mkdir(exist_ok=True)
    say(f"## Phát hành vào {repo}, bước {step}")
    dict(zip(STEPS, (check, draft, publish, discard, close_door)))[step](hub, order, work)
    if step == "nhap":
        say("**Xong bản nháp, khách chưa thấy gì.** Xem lại rồi chạy bước cong-khai.")


if __name__ == "__main__":
    try:
        main(*sys.argv[1:])
    except Stop as error:
        say(f"**DỪNG: {error}**")
        sys.exit(1)
