import math
from typing import List, Optional
from collections import deque


# ============================================================
# BAGIAN 1: ADVANCED SORTER (Sorting Lanjutan)
# ============================================================

class ListNode:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next

    def __repr__(self):
        return f"ListNode({self.data})"


class AdvancedSorter:
    def __init__(self):
        pass

    # =========================================================
    # 1. ARRAY MERGE SORT (Virtual Sublists + Single tmpArray)
    # =========================================================

    def sort_array(self, arr: List[int]) -> List[int]:
        if len(arr) <= 1:
            return arr
        tmp_array = [0] * len(arr)  # Single temporary array, dialokasikan SEKALI
        self._rec_merge_sort(arr, 0, len(arr) - 1, tmp_array)
        return arr

    def _rec_merge_sort(self, arr, first, last, tmp_array):
        if first >= last:
            return
        mid = (first + last) // 2
        self._rec_merge_sort(arr, first, mid, tmp_array)
        self._rec_merge_sort(arr, mid + 1, last, tmp_array)
        self._merge_virtual(arr, first, mid, last, tmp_array)

    def _merge_virtual(self, arr, left_start, mid, right_end, tmp_array):
        """
        Menggabungkan dua virtual sublist arr[left_start..mid] dan arr[mid+1..right_end].
        Menggunakan tmp_array sebagai buffer sementara (tidak membuat array baru).
        STABLE: saat elemen sama, ambil dari sublist kiri terlebih dahulu (<=).
        """
        a = left_start       # pointer ke sublist kiri
        b = mid + 1          # pointer ke sublist kanan
        k = left_start       # pointer ke tmp_array

        # Gabungkan dua sublist ke tmp_array
        while a <= mid and b <= right_end:
            # Gunakan <= agar STABLE (elemen kiri diambil duluan jika sama)
            if arr[a] <= arr[b]:
                tmp_array[k] = arr[a]
                a += 1
            else:
                tmp_array[k] = arr[b]
                b += 1
            k += 1

        # Salin sisa sublist kiri (jika ada)
        while a <= mid:
            tmp_array[k] = arr[a]
            a += 1
            k += 1

        # Salin sisa sublist kanan (jika ada)
        while b <= right_end:
            tmp_array[k] = arr[b]
            b += 1
            k += 1

        # Salin kembali dari tmp_array ke arr
        for i in range(left_start, right_end + 1):
            arr[i] = tmp_array[i]

    # =========================================================
    # 2. LINKED LIST MERGE SORT (Fast-Slow + Dummy Merge)
    # =========================================================

    def sort_linked_list(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # Base case: list kosong atau hanya 1 node
        if head is None or head.next is None:
            return head

        # Split menggunakan fast-slow pointer
        right_head = self._split_linked_list(head)
        left_head = head

        # Rekursi pada masing-masing sublist
        left_sorted = self.sort_linked_list(left_head)
        right_sorted = self.sort_linked_list(right_head)

        # Gabungkan dua sublist terurut
        return self._merge_linked_lists(left_sorted, right_sorted)

    def _split_linked_list(self, head: ListNode) -> Optional[ListNode]:
        """
        Menemukan titik tengah list menggunakan teknik fast-slow pointer.
        - midPoint (slow): bergerak 1 langkah per iterasi
        - curNode (fast): bergerak 2 langkah per iterasi
        Ketika curNode mencapai akhir, midPoint berada di tengah.
        Kompleksitas: O(n/2) traversal, O(1) ruang tambahan.
        """
        midPoint = head           # slow pointer
        curNode = head.next       # fast pointer (mulai dari head.next agar split seimbang)

        # Loop selama fast pointer masih bisa melangkah 2 kali
        while curNode is not None and curNode.next is not None:
            midPoint = midPoint.next       # slow: 1 langkah
            curNode = curNode.next.next    # fast: 2 langkah

        # midPoint kini berada di tengah
        right_head = midPoint.next   # head sublist kanan
        midPoint.next = None         # putus link → sublist kiri berakhir di midPoint

        return right_head

    def _merge_linked_lists(self, listA: Optional[ListNode], listB: Optional[ListNode]) -> Optional[ListNode]:
        """
        Menggabungkan dua linked list terurut secara STABLE.
        Menggunakan dummy node sebagai sentinel (1 node statis, bukan per-elemen).
        Hanya memodifikasi pointer .next — tidak mengalokasikan node baru.
        Kompleksitas ruang: O(1) (di luar stack rekursi pemanggil).
        """
        dummy = ListNode(0)   # Dummy node sebagai sentinel (1 node statis per merge)
        tail = dummy           # tail selalu menunjuk ke node terakhir yang sudah digabung

        while listA is not None and listB is not None:
            # STABLE: jika sama, ambil dari listA (sublist kiri) terlebih dahulu
            if listA.data <= listB.data:
                tail.next = listA
                listA = listA.next
            else:
                tail.next = listB
                listB = listB.next
            tail = tail.next   # geser tail ke node yang baru saja ditambahkan

        # Sambungkan sisa list yang belum habis (O(1) operasi pointer)
        tail.next = listA if listA is not None else listB

        return dummy.next   # head dari list gabungan

    # =========================================================
    # 3. QUICK SORT dengan Median-of-Three Pivot + Depth Limiter
    # =========================================================

    def sort_quick(self, arr: List[int]) -> List[int]:
        """Entry point untuk Quick Sort dengan depth limiter."""
        if len(arr) <= 1:
            return arr
        n = len(arr)
        max_depth = int(2 * math.log2(n)) if n > 1 else 1
        self._quick_sort_recursive(arr, 0, len(arr) - 1, 0, max_depth)
        return arr

    def _quick_sort_recursive(self, arr, first, last, depth, max_depth):
        if first >= last:
            return

        n = last - first + 1

        # Depth Limiter: jika kedalaman rekursi melebihi 2*log2(n), fallback ke Merge Sort
        if depth > max_depth:
            # Sortir subarray arr[first..last] menggunakan Merge Sort
            sub = arr[first:last + 1]
            self.sort_array(sub)
            arr[first:last + 1] = sub
            return

        pivot_pos = self.partition_quick(arr, first, last)
        self._quick_sort_recursive(arr, first, pivot_pos - 1, depth + 1, max_depth)
        self._quick_sort_recursive(arr, pivot_pos + 1, last, depth + 1, max_depth)

    def partition_quick(self, arr: List[int], first: int, last: int) -> int:
        """
        Partisi in-place menggunakan Median-of-Three pivot.
        Langkah:
        1. Hitung mid = (first + last) // 2
        2. Urutkan arr[first], arr[mid], arr[last] → median otomatis masuk ke arr[first]
        3. Jalankan partisi standar dengan pivot = arr[first]

        Catatan stabilitas: partisi in-place ini TIDAK STABLE karena swap jarak jauh
        dapat mengubah urutan relatif elemen bernilai sama. Untuk kebutuhan stable sort,
        gunakan sort_array() (Merge Sort) sebagai gantinya.
        """
        mid = (first + last) // 2

        # --- Median-of-Three: urutkan arr[first], arr[mid], arr[last] ---
        # Tujuan: menempatkan median di arr[first] sebagai pivot
        if arr[first] > arr[mid]:
            arr[first], arr[mid] = arr[mid], arr[first]
        if arr[first] > arr[last]:
            arr[first], arr[last] = arr[last], arr[first]
        if arr[mid] > arr[last]:
            arr[mid], arr[last] = arr[last], arr[mid]
        # Setelah 3 swap di atas: arr[first] <= arr[mid] <= arr[last]
        # Gunakan arr[mid] sebagai pivot (nilai median), tukar ke posisi first
        arr[first], arr[mid] = arr[mid], arr[first]
        # Kini arr[first] = median (pivot)

        # --- Partisi standar (in-place, Listing 12.5 style) ---
        pivot = arr[first]
        left = first + 1
        right = last

        while left <= right:
            # Geser left ke kanan selama elemen <= pivot
            while left <= right and arr[left] <= pivot:
                left += 1
            # Geser right ke kiri selama elemen > pivot
            while left <= right and arr[right] > pivot:
                right -= 1
            # Tukar jika left dan right belum bertemu
            if left < right:
                arr[left], arr[right] = arr[right], arr[left]
                left += 1
                right -= 1

        # Tempatkan pivot ke posisi akhirnya
        arr[first], arr[right] = arr[right], arr[first]
        return right   # posisi akhir pivot


# ============================================================
# BAGIAN 2: EXPRESSION-DRIVEN IN-PLACE HEAPSORT
# ============================================================

class ExprHeapSorter:
    def __init__(self, expr_str: str):
        self.expr = expr_str
        self.values = []

    def parse_and_evaluate(self) -> List[int]:
        """Membangun pohon ekspresi, mengevaluasi, mengembalikan list nilai integer."""
        # Tokenize: hapus spasi, jadikan deque karakter
        tokens = deque(c for c in self.expr if c != ' ')
        root = self._build_tree(tokens)
        if root is None:
            raise ValueError("Ekspresi kosong atau tidak valid")
        result = self._eval_tree(root)
        # _eval_tree mengembalikan nilai numerik dari root
        self.values = [int(result)]
        return self.values

    def _build_tree(self, tokens: deque) -> Optional[dict]:
        """
        Membangun pohon ekspresi secara rekursif dari antrian token.
        Sesuai Listing 13.9:
        - Jika token '(' → rekursi bangun subtree kiri, baca operator, rekursi bangun
          subtree kanan, konsumsi ')'
        - Jika token adalah digit/angka → buat leaf node
        Menggunakan dict: {'val': str, 'left': node|None, 'right': node|None}
        """
        if not tokens:
            return None

        token = tokens.popleft()

        if token == '(':
            # Ekspresi terparentheses: ( left_expr operator right_expr )
            left = self._build_tree(tokens)     # bangun subtree kiri

            if not tokens:
                raise ValueError("Token operator tidak ditemukan")
            operator = tokens.popleft()         # baca operator: +, -, *, /

            if operator not in ('+', '-', '*', '/'):
                raise ValueError(f"Token tidak valid: '{operator}'")

            right = self._build_tree(tokens)    # bangun subtree kanan

            # Konsumsi ')'
            if not tokens:
                raise ValueError("Tanda kurung tutup ')' tidak ditemukan")
            closing = tokens.popleft()
            if closing != ')':
                raise ValueError(f"Diharapkan ')', ditemukan '{closing}'")

            return {'val': operator, 'left': left, 'right': right}

        elif token.isdigit() or (token == '-' and tokens and tokens[0].isdigit()):
            # Baca multi-digit number (misalnya "12", "100")
            num_str = token
            while tokens and tokens[0].isdigit():
                num_str += tokens.popleft()
            return {'val': num_str, 'left': None, 'right': None}

        else:
            raise ValueError(f"Token tidak dikenali: '{token}'")

    def _eval_tree(self, node: Optional[dict]):
        """
        Evaluasi pohon ekspresi secara postorder (rekursif).
        - Leaf node: kembalikan nilai numerik
        - Internal node (operator): evaluasi kiri dan kanan, aplikasikan operator
        - Handle pembagian nol → raise ValueError
        """
        if node is None:
            raise ValueError("Node kosong saat evaluasi")

        # Leaf node: operand
        if node['left'] is None and node['right'] is None:
            return float(node['val'])

        # Evaluasi subtree kiri dan kanan terlebih dahulu (postorder)
        left_val = self._eval_tree(node['left'])
        right_val = self._eval_tree(node['right'])

        op = node['val']
        if op == '+':
            return left_val + right_val
        elif op == '-':
            return left_val - right_val
        elif op == '*':
            return left_val * right_val
        elif op == '/':
            if right_val == 0:
                raise ValueError("Pembagian dengan nol (division by zero)")
            return left_val / right_val
        else:
            raise ValueError(f"Operator tidak dikenal: '{op}'")

    def heapsort_inplace(self, arr: List[int]) -> List[int]:
        """
        Mengurutkan array secara ascending menggunakan in-place heapsort.
        Fase 1: Bangun max-heap dari bawah ke atas (O(n))
        Fase 2: Ekstraksi berulang — swap root dengan akhir, sift-down (O(n log n))
        Total: O(n log n), ruang tambahan: O(1) (hanya variabel indeks)
        """
        n = len(arr)
        if n <= 1:
            return arr

        # Fase 1: Bangun max-heap in-place
        # Mulai dari node internal terakhir (indeks n//2 - 1) hingga root (indeks 0)
        for i in range(n // 2 - 1, -1, -1):
            self._sift_down(arr, n, i)

        # Fase 2: Ekstraksi & sort
        # Setiap iterasi: pindahkan elemen maksimum (root) ke posisi akhir,
        # lalu pulihkan heap property dengan sift-down
        for end in range(n - 1, 0, -1):
            arr[0], arr[end] = arr[end], arr[0]   # swap root dengan elemen terakhir
            self._sift_down(arr, end, 0)           # sift-down dengan heap_size berkurang

        return arr

    def _sift_down(self, arr: List[int], heap_size: int, idx: int):
        """
        Memulihkan heap order property setelah elemen di posisi idx mungkin melanggar
        max-heap property.
        Algoritma: bandingkan idx dengan child kiri (2i+1) dan kanan (2i+2),
        tukar dengan anak terbesar jika perlu, ulangi ke bawah.
        Jumlah perbandingan maksimum: 2 * floor(log2(n)) = O(log n)
        """
        while True:
            largest = idx
            left = 2 * idx + 1    # indeks child kiri
            right = 2 * idx + 2   # indeks child kanan

            # Cek apakah child kiri lebih besar dari current largest
            if left < heap_size and arr[left] > arr[largest]:
                largest = left

            # Cek apakah child kanan lebih besar dari current largest
            if right < heap_size and arr[right] > arr[largest]:
                largest = right

            # Jika tidak ada swap yang diperlukan, heap property sudah terpenuhi
            if largest == idx:
                break

            # Tukar idx dengan anak terbesar, lanjutkan sift-down ke bawah
            arr[idx], arr[largest] = arr[largest], arr[idx]
            idx = largest   # update idx ke posisi baru, lanjut loop

    def is_complete_tree(self, arr: List[int]) -> bool:
        """
        Memvalidasi apakah array memenuhi properti complete binary tree.
        Pada complete binary tree berbasis array, semua indeks 0..n-1 harus terisi
        tanpa "lubang" — tidak boleh ada node dengan indeks valid yang parent-nya
        tidak ada atau ada gap di antara node.

        Properti complete binary tree pada array:
        - Untuk setiap node i (0 <= i < n):
          - Child kiri ada di 2*i+1 (valid jika < n)
          - Child kanan ada di 2*i+2 (valid jika < n)
        - Tidak boleh ada situasi di mana node kanan ada (2*i+2 < n) tapi
          node kiri tidak ada (2*i+1 >= n) — ini melanggar complete tree property

        Untuk array berukuran n dengan indeks 0..n-1, sebenarnya setiap array
        selalu merepresentasikan complete binary tree (karena pengisian level-by-level
        tanpa gap secara otomatis). Validasi utama: pastikan tidak ada "lubang" internal.
        """
        n = len(arr)
        if n == 0:
            return True

        # Cek setiap node internal
        for i in range(n):
            left_child = 2 * i + 1
            right_child = 2 * i + 2

            # Jika child kanan ada tapi child kiri tidak ada → melanggar complete tree
            if right_child < n and left_child >= n:
                return False

            # Jika indeks node melebihi n-1, tapi seharusnya ada child → gap/lubang
            # (Kasus ini tidak mungkin terjadi pada array Python yang kontinu,
            #  tapi validasi eksplisit untuk keamanan)
            if left_child < n and i >= n:
                return False

        # Array 0..n-1 yang kontinu selalu merupakan complete binary tree
        return True


# ============================================================
# FUNGSI HELPER: Konversi linked list ↔ Python list
# ============================================================

def list_to_linked(lst: List) -> Optional[ListNode]:
    """Konversi Python list ke singly linked list."""
    if not lst:
        return None
    head = ListNode(lst[0])
    current = head
    for val in lst[1:]:
        current.next = ListNode(val)
        current = current.next
    return head

def linked_to_list(head: Optional[ListNode]) -> List:
    """Konversi singly linked list ke Python list."""
    result = []
    current = head
    while current:
        result.append(current.data)
        current = current.next
    return result


# ============================================================
# TEST & DEMONSTRASI
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("BAGIAN 1: AdvancedSorter")
    print("=" * 60)

    sorter = AdvancedSorter()

    # --- Test 1: Array Merge Sort ---
    print("\n[1] Array Merge Sort (Virtual Sublists + Single tmpArray)")
    arr1 = [38, 27, 43, 3, 9, 82, 10]
    print(f"  Input : {arr1}")
    result1 = sorter.sort_array(arr1.copy())
    print(f"  Output: {result1}")

    # Test stabilitas dengan elemen duplikat
    arr2 = [5, 3, 5, 1, 3, 2, 1]
    print(f"  Input (duplikat): {arr2}")
    result2 = sorter.sort_array(arr2.copy())
    print(f"  Output: {result2}")

    # --- Test 2: Linked List Merge Sort ---
    print("\n[2] Linked List Merge Sort (Fast-Slow + Dummy Node)")
    ll_input = [38, 27, 43, 3, 9, 82, 10]
    head = list_to_linked(ll_input)
    print(f"  Input : {ll_input}")
    sorted_head = sorter.sort_linked_list(head)
    print(f"  Output: {linked_to_list(sorted_head)}")

    # Test stabilitas linked list
    ll_input2 = [5, 3, 5, 1, 3, 2, 1]
    head2 = list_to_linked(ll_input2)
    sorted_head2 = sorter.sort_linked_list(head2)
    print(f"  Input (duplikat): {ll_input2} → Output: {linked_to_list(sorted_head2)}")

    # --- Test 3: Quick Sort (Median-of-Three) ---
    print("\n[3] Quick Sort (Median-of-Three + Depth Limiter)")
    arr3 = [38, 27, 43, 3, 9, 82, 10]
    result3 = sorter.sort_quick(arr3.copy())
    print(f"  Input : {arr3}")
    print(f"  Output: {result3}")

    # Test worst-case: data terurut terbalik (depth limiter seharusnya aktif)
    arr_desc = list(range(100, 0, -1))
    result_desc = sorter.sort_quick(arr_desc.copy())
    print(f"  Reverse sorted (100..1) → Sorted: {result_desc[:10]}... ✓")

    print("\n" + "=" * 60)
    print("BAGIAN 2: ExprHeapSorter")
    print("=" * 60)

    # --- Test 4: Expression Tree ---
    print("\n[4] Expression Tree: ((8 * 5) + (9 / (7 - 4)))")
    expr = "((8*5)+(9/(7-4)))"
    ehs = ExprHeapSorter(expr)
    try:
        result = ehs.parse_and_evaluate()
        print(f"  Ekspresi: {expr}")
        print(f"  Hasil evaluasi: {result[0]}")  # 8*5=40, 9/(7-4)=3, 40+3=43
        print(f"  Ekspektasi: {8*5 + 9/(7-4)}")
    except ValueError as e:
        print(f"  Error: {e}")

    # --- Test 5: In-Place HeapSort ---
    print("\n[5] In-Place HeapSort")
    data = [43, 17, 8, 99, 34, 56, 2, 71]
    print(f"  Input : {data}")
    ehs2 = ExprHeapSorter("")
    sorted_data = ehs2.heapsort_inplace(data.copy())
    print(f"  Output: {sorted_data}")

    # --- Test 6: Complete Tree Validator ---
    print("\n[6] Complete Tree Validator")
    arr_sorted = sorted_data
    print(f"  Array terurut {arr_sorted}")
    print(f"  is_complete_tree: {ehs2.is_complete_tree(arr_sorted)}")
    print(f"  Array kosong: {ehs2.is_complete_tree([])}")
    print(f"  Array 1 elemen: {ehs2.is_complete_tree([5])}")

    # --- Test 7: Division by Zero ---
    print("\n[7] Error Handling: Division by Zero")
    expr_zero = "((4/(3-3))+1)"
    ehs3 = ExprHeapSorter(expr_zero)
    try:
        ehs3.parse_and_evaluate()
    except ValueError as e:
        print(f"  Tertangkap dengan benar: {e}")

    print("\n✅ Semua test selesai.")