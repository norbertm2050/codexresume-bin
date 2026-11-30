import json
import os
from pathlib import Path
import re
import sys


ARCHIVES = {
    f"codexresume-{platform}-{arch}.tar.gz"
    for platform in ("linux", "macos")
    for arch in ("x86_64", "aarch64")
}
REQUIRED_ASSETS = ARCHIVES | {f"{name}.sha256" for name in ARCHIVES} | {"upstream.txt"}
VERSION = re.compile(r"[0-9]+[.][0-9]+[.][0-9]+")
TAG = re.compile(r"v([0-9]+)[.]([0-9]+)[.]([0-9]+)-([1-9][0-9]*)")


def tag_key(tag):
    return tuple(map(int, TAG.fullmatch(tag).groups()))


def version_key(version):
    return tuple(map(int, version.split(".")))


def plan(index_path, releases_path, tags_path):
    releases = {
        release["tag_name"]: release
        for page in json.loads(releases_path.read_text())
        for release in page
        if TAG.fullmatch(release["tag_name"])
    }
    published = [
        tag for tag, release in releases.items()
        if not release["draft"] and not release["prerelease"]
    ]
    newest_published = max(map(tag_key, published), default=(0, 0, 0, 0))

    def build_spec(version, checksum, tag, latest):
        if not VERSION.fullmatch(version) or not re.fullmatch(r"[0-9a-f]{64}", checksum):
            raise ValueError(f"Invalid upstream source for {tag}")
        return dict(version=version, checksum=checksum, tag=tag, latest=latest)

    if os.environ["GITHUB_REF_TYPE"] == "tag":
        version, checksum = Path("upstream.txt").read_text().split()
        tag = os.environ["GITHUB_REF_NAME"]
        if not TAG.fullmatch(tag) or tag_key(tag)[:3] != version_key(version):
            raise ValueError("The release tag must match the version pinned in upstream.txt")
        return [] if tag in published else [build_spec(version, checksum, tag, tag_key(tag) > newest_published)]

    stable = {
        item["vers"]: item["cksum"]
        for item in map(json.loads, index_path.read_text().splitlines())
        if not item["yanked"] and VERSION.fullmatch(item["vers"])
    }
    if not stable:
        raise ValueError("The crates.io index contains no stable codexresume versions")
    reserved = {
        tag["name"]
        for page in json.loads(tags_path.read_text())
        for tag in page
        if TAG.fullmatch(tag["name"])
    } | set(releases)
    versions = sorted(stable, key=version_key, reverse=True)
    newest = versions[0]
    revision = os.environ.get("PACKAGE_REVISION", "")
    if revision:
        if not re.fullmatch(r"[1-9][0-9]*", revision):
            raise ValueError("package_revision must be a positive integer")
        tag = f"v{newest}-{revision}"
        if tag in published:
            return []
        if tag in reserved and tag not in releases:
            raise ValueError(f"Git tag {tag} is already in use. Choose an unused packaging revision.")
        return [build_spec(newest, stable[newest], tag, tag_key(tag) > newest_published)]

    result = []
    for version in versions:
        matching = [tag for tag in reserved if tag.startswith(f"v{version}-")]
        if any(
            tag in published and REQUIRED_ASSETS.issubset(asset["name"] for asset in releases[tag]["assets"])
            for tag in matching
        ):
            continue
        highest = max(matching, key=tag_key, default=None)
        if highest in releases and releases[highest]["draft"]:
            tag = highest
        else:
            next_revision = tag_key(highest)[3] + 1 if highest else 1
            tag = f"v{version}-{next_revision}"
        result.append(build_spec(version, stable[version], tag, version == newest and tag_key(tag) > newest_published))
    return result


if __name__ == "__main__":
    print(json.dumps(plan(*(Path(arg) for arg in sys.argv[1:])), separators=(",", ":")))
