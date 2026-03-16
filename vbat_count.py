import re
import sys

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: script.exe <arg1> <arg2>")
        sys.exit(1)

    arg1 = sys.argv[1]
    arg2 = sys.argv[2]
    print(f"Argument 1: {arg1}, Argument 2: {arg2}")
#以上的部分是为了转化为exe文件的

with open('vbat.txt', 'r') as f:
    lines = f.read()
    # print(lines)
    # print(type(lines))
    read_ret = re.findall(r'\d{4}',lines)
    print(read_ret)
    # print(type(read_ret))
    # for i in read_ret:

    #清空文件内容
    with open("ret_vbat.txt", "w") as file:
        pass
    for i in range(0,101,1):
        array = int(read_ret[i])
        read_ret[i] = array
        # print(f"{type(read_ret[i])}:{read_ret[i]}")
        if(i != 0):
            vbat_ret = read_ret[i] - read_ret[i-1]
            # print(f"{vbat_ret}")
            with open('ret_vbat.txt', 'a') as f1:
                f1.write(f"{vbat_ret},//{i}%\n")
                if(i%10 == 0):
                    f1.write("\n")





