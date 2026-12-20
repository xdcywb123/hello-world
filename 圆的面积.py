import math


def main():
    while True:
        s = input("请输入圆的半径：").strip()
        try:
            r = float(s)
        except ValueError:
            print("不是数字，已排除。")
            continue

        if not math.isfinite(r):
            print("不是有效数字，已排除。")
            continue

        if r < 0:
            print("半径不能是负数，已排除。")
            continue

        area = math.pi * r * r
        print(f"圆的面积是：{area}")
        break


if __name__ == "__main__":
    main()
