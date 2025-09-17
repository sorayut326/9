import requests
from tkinter import *

def get_lottery_results():
    url = "https://lotto.api.rayriffy.com/latest"
    response = requests.get(url)
    data = response.json()

    results = {}
    try:
        results["งวด"] = data["response"]["date"]
        results["รางวัลที่ 1"] = data["response"]["prizes"][0]["number"]

        # เช็คเลขท้าย 2 ตัว
        if "last2" in data["response"]["runningNumbers"]:
            results["เลขท้าย 2 ตัว"] = data["response"]["runningNumbers"]["last2"][0]["number"]

        # เช็คเลขหน้า 3 ตัว
        if "first3" in data["response"]["runningNumbers"]:
            results["เลขหน้า 3 ตัว"] = [n["number"] for n in data["response"]["runningNumbers"]["first3"]]

        # เช็คเลขท้าย 3 ตัว
        if "last3" in data["response"]["runningNumbers"]:
            results["เลขท้าย 3 ตัว"] = [n["number"] for n in data["response"]["runningNumbers"]["last3"]]

    except Exception as e:
        results["error"] = f"ไม่สามารถดึงข้อมูลได้: {e}"
    return results

def show_results():
    results = get_lottery_results()
    text_box.delete("1.0", END)

    if "error" in results:
        text_box.insert(END, results["error"])
    else:
        text_box.insert(END, f"🎉 ผลสลากกินแบ่งรัฐบาล\n\n")
        text_box.insert(END, f"งวดวันที่: {results['งวด']}\n")
        text_box.insert(END, f"รางวัลที่ 1: {results['รางวัลที่ 1']}\n")

        if "เลขท้าย 2 ตัว" in results:
            text_box.insert(END, f"เลขท้าย 2 ตัว: {results['เลขท้าย 2 ตัว']}\n")

        if "เลขหน้า 3 ตัว" in results:
            text_box.insert(END, f"เลขหน้า 3 ตัว: {', '.join(results['เลขหน้า 3 ตัว'])}\n")

        if "เลขท้าย 3 ตัว" in results:
            text_box.insert(END, f"เลขท้าย 3 ตัว: {', '.join(results['เลขท้าย 3 ตัว'])}\n")

# GUI
root = Tk()
root.title("โปรแกรมตรวจผลสลากกินแบ่งรัฐบาล")
root.geometry("500x400")

title_label = Label(root, text="โปรแกรมตรวจผลสลากกินแบ่งรัฐบาล", font=("Arial", 16, "bold"))
title_label.pack(pady=10)

button = Button(root, text="ดึงผลรางวัล", command=show_results, font=("Arial", 12))
button.pack(pady=5)

text_box = Text(root, height=15, width=55, font=("Courier New", 12))
text_box.pack(pady=10)

root.mainloop()
