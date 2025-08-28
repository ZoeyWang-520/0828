# 全域變數
targetPoint = 0
currentPoint = 0

def main_state_machine():
    global targetPoint
    global currentPoint

    state = "off"  # 初始狀態：關閉

    while True:
        print("\n=== 主選單 ===")
        print("1: Servo ON")
        print("2: Servo OFF")
        print("3: 設定目標點")
        print("4: 移動到目標點")
        print("5: 顯示目前位置")
        print("6: 離開")

        select = input("請輸入選項: ")

        if select == "1":
            if state != "off":
                print("狀態錯誤，state =", state)
            else:
                print("伺服啟動")
                state = "on"

        elif select == "2":
            if state == "on" or state == "ready_run":
                print("伺服關閉")
                state = "off"
            else:
                print("狀態錯誤，state =", state)

        elif select == "3":
            if state == "on":
                try:
                    targetPoint = float(input("請輸入目標點: "))
                    state = "ready_run"
                except ValueError:
                    print("請輸入正確的數字")
            else:
                print("狀態錯誤，state =", state)

        elif select == "4":
            if state == "ready_run":
                print("移動到目標點:", targetPoint)
                currentPoint = targetPoint
                state = "on"
            else:
                print("狀態錯誤，state =", state)

        elif select == "5":
            print("目前位置為:", currentPoint)

        elif select == "6":
            print("離開程式")
            return

        else:
            print("無效輸入，請重新選擇")

if __name__ == "__main__":
    # 呼叫主程式
    main_state_machine()
