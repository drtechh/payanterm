try:
    outfile = open("shopping.txt", "w", encoding="utf-8")
    items = ["ماست\n", "شیر\n", "چای\n", "قند\n", "ماکارونی\n"]
    outfile.writelines(items)
    outfile.close()

    input("فایل ساخته شد. برای ادامه Enter را بزنید...")

    infile = open("shopping.txt", "r", encoding="utf-8")
    content = infile.read()
    infile.close()
    print(content)

    if "شیر" in content:
        print("کلمه «شیر» در فایل وجود دارد")
    else:
        print("کلمه «شیر» در فایل وجود ندارد")

except FileNotFoundError:
    print("خطا: فایل پیدا نشد")
except OSError:
    print("خطا در کار با فایل")
