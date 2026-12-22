# 作業編號：HW11
# 班級：行銷二甲
# 姓名：梁睿桐
# 學號：D1446570

# 共同設定：輸入自己的完整學號
student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)

# 原始資料
BUDGET = 100 + S
candidates = [
    {"id": f"{student_id}-A", "cost": BUDGET // 2, "unsubscribed": False},
    {"id": f"{student_id}-A", "cost": BUDGET // 2, "unsubscribed": False},
    {"id": f"{student_id}-B", "cost": 1, "unsubscribed": True},
    {"id": f"{student_id}-C", "cost": BUDGET + 1, "unsubscribed": False},
    {"id": f"{student_id}-D", "cost": BUDGET - BUDGET // 2, "unsubscribed": False},
    {"id": f"{student_id}-E", "cost": 0, "unsubscribed": False},
    {"id": f"{student_id}-F", "cost": 1, "unsubscribed": False},
    {"id": f"{student_id}-G", "cost": 0, "unsubscribed": False},
]

# ---------- 測試一 ----------
MAX_SENDS = 3
print("\n學號", student_id, "測試一", "預算", BUDGET, "人數上限", MAX_SENDS)
remaining = BUDGET
sent_ids = []
i = 0
checked = 0

while i < len(candidates):
    if len(sent_ids) >= MAX_SENDS:
        break
    person = candidates[i]
    cid = person["id"]
    cost = person["cost"]
    unsubscribed = person["unsubscribed"]
    i += 1
    checked += 1

    if cid in sent_ids:
        status = "重複"
        print(cid, status, "剩餘預算:", remaining, "累計成功:", len(sent_ids))
        continue
    if unsubscribed:
        status = "已退訂"
        print(cid, status, "剩餘預算:", remaining, "累計成功:", len(sent_ids))
        continue
    if cost > remaining:
        status = "預算不足"
        print(cid, status, "剩餘預算:", remaining, "累計成功:", len(sent_ids))
        continue

    remaining -= cost
    sent_ids.append(cid)
    status = "已發送"
    print(cid, status, "剩餘預算:", remaining, "累計成功:", len(sent_ids))

print("成功 ID 清單:", sent_ids)
print("總花費:", BUDGET - remaining)
print("剩餘預算:", remaining)
print("實際檢查筆數:", checked)
print("未檢查筆數:", len(candidates) - checked)

# ---------- 測試二 ----------
MAX_SENDS = 4
print("\n學號", student_id, "測試二", "預算", BUDGET, "人數上限", MAX_SENDS)
remaining = BUDGET
sent_ids = []
i = 0
checked = 0

while i < len(candidates):
    if len(sent_ids) >= MAX_SENDS:
        break
    person = candidates[i]
    cid = person["id"]
    cost = person["cost"]
    unsubscribed = person["unsubscribed"]
    i += 1
    checked += 1

    if cid in sent_ids:
        status = "重複"
        print(cid, status, "剩餘預算:", remaining, "累計成功:", len(sent_ids))
        continue
    if unsubscribed:
        status = "已退訂"
        print(cid, status, "剩餘預算:", remaining, "累計成功:", len(sent_ids))
        continue
    if cost > remaining:
        status = "預算不足"
        print(cid, status, "剩餘預算:", remaining, "累計成功:", len(sent_ids))
        continue

    remaining -= cost
    sent_ids.append(cid)
    status = "已發送"
    print(cid, status, "剩餘預算:", remaining, "累計成功:", len(sent_ids))

print("成功 ID 清單:", sent_ids)
print("總花費:", BUDGET - remaining)
print("剩餘預算:", remaining)
print("實際檢查筆數:", checked)
print("未檢查筆數:", len(candidates) - checked)