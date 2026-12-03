from flask import Flask, request, render_template
from datetime import datetime
import random # ランダムデータ作成のためのライブラリ

app = Flask(__name__)

# 1. プロジェクトのトップ（じゃんけんアプリや、課題のアプリへのリンクを配置するだけ）
@app.route('/')
def index():
    return render_template('index.html')


# 2. じゃんけんアプリの入力フォーム
@app.route('/janken')
def janken():
    # じゃんけんの入力画面のテンプレートを呼び出し
    return render_template('janken_form.html')


# 3. じゃんけんデータ送信先とじゃんけん結果表示画面
@app.route('/janken/play', methods=["POST"])
def janken_play():

    # <input type="text" id="your_name" name="name">
    name = request.form.get("name")
    if not name:
        name = "名無しさん"
    
    # <input type="radio" id="hand_rock" value="rock" name="hand">
    # <input type="radio" id="hand_scissor" value="scissor" name="hand">
    # <input type="radio" id="hand_paper" value="paper" name="hand">
    hand = request.form.get("hand", None)

    # リストの中からランダムに選ぶ
    cpu = random.choice(["rock", "scissor", "paper"])

    # じゃんけん処理
    settai = request.form.get("is_settai") is not None
    win = False
    if hand == cpu and not settai:
        result_message = "あいこ"
    else:
        if hand == "rock":
            if settai:
                cpu = "scissor"
            if cpu == "scissor":
                win = True
                result_message = "{}の勝ち".format(name)
            else:
                result_message = "{}の負け".format(name)
        elif hand == "scissor":
            if settai:
                cpu = "paper"
            if cpu == "paper":
                win = True
                result_message = "{}の勝ち".format(name)
            else:
                result_message = "{}の負け".format(name)
        elif hand == "paper":
            if settai:
                cpu = "rock"
            if cpu == "rock":
                win = True
                result_message = "{}の勝ち".format(name)
            else:
                result_message = "{}の負け".format(name)
        else:
            result_message = "後出しはダメです。"

    # 渡したいデータを先に定義しておいてもいいし、テンプレートを先に作っておいても良い
    return render_template('janken_play.html',
                           result_message=result_message,
                           name=name,
                           hand=hand,
                           cpu=cpu,
                           is_win=win)


@app.route('/uranai')
def uranai():
    return render_template('uranai_form.html')


@app.route('/uranai/play', methods=["POST"])
def uranai_play():
    incorrect = False
    name = request.form.get("name").strip()
    if not name:
        incorrect = True

    birthday_str = request.form.get("birthday")

    # 現在日付を yyyyMMdd 形式の整数にする例 (例: 20261116)
    today_int = int(datetime.now().strftime("%Y%m%d"))

    # ハイフン区切りの日付文字列("2005-04-01")を検証して yyyyMMdd 形式の整数にする例
    # 不正な日付や未入力の場合は ValueError が発生するため try ~ except で捕捉できます
    try:
        birth_date = datetime.strptime(birthday_str, "%Y-%m-%d")
        birth_int = int(birth_date.strftime("%Y%m%d"))
    except ValueError:
        incorrect = True

    if not incorrect:
        results_table = [5, 1, 3, 2, 4]
        diff = abs(today_int - birth_int)
        index = (diff * len(name)) % 5
        uranai_rank = results_table[index]
    else:
        uranai_rank = 1

    if uranai_rank == 5:
        result_message = "★★★★★ 特大吉"
    elif uranai_rank == 4:
        result_message = "★★★★⭐︎ 大吉"
    elif uranai_rank == 3:
        result_message = "★★★⭐︎⭐︎ 吉"
    elif uranai_rank == 2:
        result_message = "★★⭐︎⭐︎⭐︎ 小吉"
    else:
        result_message = "★⭐︎⭐︎⭐︎⭐︎ 凶"

    if incorrect:
        result_message = "入力不備で占えませんでした"

    return render_template('uranai_play.html',
                           result_message=result_message)


if __name__ == '__main__':
    # portは適宜書き換えてください
    app.run(host="0.0.0.0", port=8888, debug=True)
