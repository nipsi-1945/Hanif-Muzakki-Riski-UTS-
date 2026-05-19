
 
# SOAL 2: Singly Linked List


class Node:
    def __init__(self, data):
        self.data = data  
        self.next = None  

class LinkedList:
    def __init__(self):
        self.head = None  

    def insert_di_awal(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node


    def insert_di_akhir(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node


    def traversal(self):
        if not self.head:
            print("Linked List Kosong")
            return
        temp = self.head
        output = []
        while temp:
            output.append(str(temp.data))
            temp = temp.next
        print(" -> ".join(output))


    def searching_data(self, key):
        temp = self.head
        while temp:
            if temp.data == key:
                print(f"Cari data {key}:")
                print("Data ditemukan")
                return True
            temp = temp.next
        print(f"Cari data {key}: Data tidak ditemukan")
        return False

   
    def delete_node(self, key):
        temp = self.head


        if temp is not None and temp.data == key:
            self.head = temp.next
            temp = None
            return

     
        prev = None
        while temp is not None and temp.data != key:
            prev = temp
            temp = temp.next

       
        if temp is None:
            print(f"Data {key} tidak ditemukan untuk dihapus.")
            return

      
        prev.next = temp.next
        temp = None



ll = LinkedList()


ll.insert_di_akhir(10)
ll.insert_di_akhir(20)
ll.insert_di_akhir(30)
ll.insert_di_akhir(40)

print("Hasil Linked List:")
ll.traversal()

print()
ll.searching_data(30)

print("\nHapus data 20:")
ll.delete_node(20)
ll.traversal()