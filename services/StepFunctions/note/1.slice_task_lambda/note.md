# 0.前提

## Step Functionsは二つのタイプがある

- Standard Workflows
- Express Workflows
  ※タイプによって、料金のコストの計算方法が変わります

---

## Standard Workflows

- ステート変換(state transition)の回数で料金計算
- 毎月前4000回は無料
- 後は $0.025 / 1000 transition

```
Start
 ↓
Lambda1
 ↓
Choice
 ↓
Lambda2
 ↓
Success
```

---

## Express Workflow

*短時間・高い頻度のEvent-drivenに向けて*

---

### 料金の計算はLambdaと同様に

- 実行回数
- 実行時間
- メモリー使用量

---

### 特徴

Startdardタイプより、

#### メリット

- 安い（短時間・高い頻度の場合）
- 実行がもっと速い
- I/Oが高い

#### デメリット

- 実行した歴史を長期的に保存できない
- 長いフローに向かない
- exactly-once 不如 Standart

---

# 1. State Machineを作成する

---

## 1.1 全体図

```
Start
 ↓
Lambda 1
 ↓
Map
 ↓
Wait State
 ↓
Lambda 2
 ↓
End
```

![1778323170908](image/note/1778323170908.png)

---

## 1.2 Lambda 1(lambda名:control_lambda)

*ソースはservices\StepFunctions\src\1.slice_task_lambda\lambda\control_lambda\lambda_function.pyを参照してください*

![1778323434515](image/note/1778323434515.png)

---

## 1.3 Map State

![1778323464013](image/note/1778323464013.png)

- JSON from previous state

```
{% $parse($states.input.body).jobs %}
```

也就是loop的来源的Array

---

## 1.4 Wait State

![1778324115104](image/note/1778324115104.png)

- 固定時間を待つ(body.waitingに設定される秒数で待機時間を設定する)

```
{% $states.input.waiting %}
```

---

## 1.5 Lambda 2(lambda名:worker_lambda)

![1778324183355](image/note/1778324183355.png)

---

# 2. 実行

*Stateごとに確認していきます*

---

## 2.1 Lambda 1(lambda名:control_lambda)

![1778324328982](image/note/1778324328982.png)

---

## 2.2 Map State

### first cycle

![1778324371252](image/note/1778324371252.png)

### second cycle

![1778324437816](image/note/1778324437816.png)

---

## 2.3 Wait State

### first cycle

![1778324530467](image/note/1778324530467.png)

### second cycle

![1778324552841](image/note/1778324552841.png)

---

## 2.4 Lambda 2(lambda名:worker_lambda)

### first cycle

![1778324663379](image/note/1778324663379.png)

### second cycle

![1778324680901](image/note/1778324680901.png)

---

## 2.5 これで全てが正常に実行されました

---

## 3.Lambdaのログを確認

---

### Lambda 1(lambda名:control_lambda)

#### 一回実行のみ
  ![1778324997321](image/note/1778324997321.png)

---

### Lambda 2(lambda名:worker_lambda)

#### 一回目

![1778325112078](image/note/1778325112078.png)


#### 二回目(一回目実行時間との間隔は設定値10sに合っています)

![1778325146486](image/note/1778325146486.png)
