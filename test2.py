

while True:
    print("\n--- 主選單 ---")
    print("1. Servo ON")
    print("2. Servo OFF")
    print("3. 設定目標點 (Set Point)")
    print("4. 移動到目標點 (Move on Target)")
    print("5. 取得目前位置 (Get Current Point)")
    print("6. 離開")

    choice = input("請輸入選項 (1-6): ")

    if choice == "1":
        print("Servo ON")
    
    elif choice == "2":
        print("Servo OFF")

    elif choice == "3":
        print("設定目標點 (Set Point)")
        point = int(input("重新設定目標點，請輸入 (0~100): "))
        if 0>point or 100<point: 
            print("請輸入0~100之間的數值")

    elif choice == "4":
        target_point = 0
        target_point = point
        print(f"移動到目標點 (Move on Target):{target_point}")
    elif choice == "5":
        current_point = 0
        current_point = target_point
        print(f"取得目前位置 (Get Current Point):{current_point}")
    elif choice == "6":
        print("離開")
        break
    