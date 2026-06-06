file=open("demo.txt",mode='r')
read_data=file.read()
print(read_data)
file.close()

file=open("demo.txt",mode='r')
read_data=file.readline()
print(read_data)
file.close()

file=open("demo.txt",mode='r')
read_data=file.readlines()
print(read_data)
file.close()


file=open("demo1.txt",mode='a')
write_data=file.write("hello pythonlife\n")
file.close()


file=open("demo1.txt",mode='a')
write_data=file.write("hello pythonlife\n")
file.close()


file=open("demo1.txt",mode='a')
write_data=file.writelines("welcome to pythonlife\n")
file.close()


file=open("sample.txt",mode='w+')
write_data=file.write("pythonlife")
print(file.tell())
file.seek(0)
read_data=file.read(4)
print(read_data)
file.close()


file=open("demo.txt",mode='r+')
read_data=file.readlines()
print(read_data)
file.close()


file=open("demo1.txt",mode='a+')
write_data=file.write("hello pythonlife\n")
file.close()