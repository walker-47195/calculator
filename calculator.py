class Calculator:
    memory=list()

    def __init__(self):
        self.record = None
    
    def input_number(self):
        while True:
            value=input('数字を入力してください。メモリーを呼び出す場合は m を入力>>')
            if value=='m':
                if self.record is None:
                    print('メモリーは空です')
                    continue
                return self.record
            else:
                try:
                    return int(value)
                except ValueError:
                    print('エラー：数字を入力してください')
# メモリー機能を導入したかったが直接数値を入力しバリューエラーでの入力判定をしているため
# このインプット文に直接メモリー変数を入力させることが出来なかった。
# 一度文字列として取り出しif文で判定した後にバリューエラーのチェックを入れた。


    def keisan(self):
        answer=self.input_number()
        expression=str(answer)

        last_number=None
        last_operator=None

        while True:
            kigou=input('計算記号を半角で入力してください(+,-,*,/,=,ac：(ｵｰﾙｸﾘｱ),c：(直前の計算をクリア))>>')

            if kigou=='=':
                break

            elif kigou=='ac':
                print('全てリセットしました')
                answer=0
                expression=0
                Calculator.memory.clear()
                return self.keisan()
            
            elif kigou=='c':
                if last_operator is None:
                    answer=0
                    print('入力をリセットしました')
                    return self.keisan()
                
                match last_operator:
                    case '+':
                        answer -= last_number
                    case '-':
                        answer += last_number
                    case '*':
                        answer /= last_number
                    case '/':
                        answer *= last_number
                print('直前の計算を取り消しました')
                continue
            
            if kigou not in['+','-','*','/']:
                print('エラー：正しい記号を半角で入力してください (+,-,*,/,=,ac,c) >>')
                continue

            number=self.input_number()

            last_number = number
            last_operator = kigou
            
            match kigou:
                case '+':
                    answer += number
                case '-':
                    answer -= number
                case '*':
                    answer *= number
                case '/':
                    if number==0:
                        print('０では割れません')
                        continue
                    answer /= number
                    
            # ↑下記をmatch文に変更
            # if kigou=='+':
            #     answer += number
            # elif kigou=='-':
            #     answer -= number
            # elif kigou=='*':
            #     answer *= number
            # elif kigou=='/':
            #     answer /= number
            
            expression += f'{kigou}{number}'

            qustion=input('メモリーに計算結果を保存しますか。 1:保存 2:スキップ>>')
            if qustion=='1':
                self.record=answer
            # 必要な時だけ保存、呼び出しができないため動作性が悪い

        print(f'答え＝{answer}')
        Calculator.memory.append(f'{expression}={answer}')
        # print(Calculator.memory)
        return answer
    
    def show_memo_all(self):
        for i, item in enumerate(Calculator.memory, 0):
            print(f'{i}: {item}')
    
    def show_memo_one(self,n):
        if 0 <= n < len(Calculator.memory):
            print(Calculator.memory[n])
        else:
            print('その番号のメモは存在しません')


while True:
    calc=Calculator()
    calc.keisan()
    while True:
        kakuninn=input('さらに計算を続けますか。1か2で教えてください。 続ける:1 やめる:2 >>')
        if kakuninn == '1' or kakuninn=='2':
            break
        else: #省略可能
            continue #省略可能
        # 別の記述方法
        # if kakuninn in ['1','2']:
        #     break
        # print('１か２で入力してください')
    if kakuninn == '1' :
        continue
    elif kakuninn=='2':
        while True:
            history=input('これまでの計算履歴を確認しますか。1か2で教えてください。 確認する:1 しない:2 >>')
            if history == '1' or history == '2':
                break
            else: #省略可能
                continue #省略可能
        if history=='1':
            calc.show_memo_all()
            break
        else:
            break
    
# calc.show_memo_one(0)
