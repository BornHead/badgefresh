# BadgeFresh

> Check whether README badges are stale, broken, or pointing at old repo paths.

## Why

A broken badge is a tiny detail that makes an open-source repo feel abandoned immediately.

`badgefresh` scans a README for badge/image links, fetches them, and tells you which ones look broken or suspicious.

## Usage

```bash
python3 main.py README.md
```

## Example output

```text
found_badges: 3
broken: 1
suspicious: 1
- broken: https://img.shields.io/badge/demo-missing-red
- suspicious: https://github.com/old-owner/old-repo/actions/workflows/ci.yml/badge.svg
```

## 한국어

**BadgeFresh**는 README 안의 배지 링크를 검사해서 깨졌거나 오래된 경로를 가리키는 항목을 알려주는 도구입니다.

### 사용법

```bash
python3 main.py README.md
```

## 中文

**BadgeFresh** 会扫描 README 中的徽章链接，并标记失效或可疑的旧仓库路径。

### 用法

```bash
python3 main.py README.md
```
