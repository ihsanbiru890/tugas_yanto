# tugas queue dan stack
# belajar queue
queue = []

queue.append("1")
queue.append("2")
queue.append("3")
queue.append("4")
queue.append("5")
queue.append("6")
queue.append("7")

print("isi queue:", queue)

dequeued_satu = queue.pop(0)
dequeued_dua = queue.pop(0)
dequeued_tiga = queue.pop(0)
print(f"elemen yang keluar: {dequeued_satu}")
print(f"elemen yang keluar: {dequeued_dua}")
print(f"elemen yang keluar: {dequeued_tiga}")
print(f"isi queue setelah dihapus: {queue}")

# belajar stack
stack = []

stack.append("A")
stack.append("B")
stack.append("c")
stack.append("D")
stack.append("E")
stack.append("F")
stack.append("G")

print("isi stack:", stack)

print("elemen teratas:" ,stack[-1])
print("elemen teratas:" ,stack[2])
print("ambil elemen:" ,stack.pop())
print("isi stack setelah pop:" ,stack)

