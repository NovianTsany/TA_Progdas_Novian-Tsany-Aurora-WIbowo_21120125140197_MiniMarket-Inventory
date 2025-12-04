from typing import List, Optional

class Item:
    """Class dasar: menyimpan nama, harga, stok."""
    def __init__(self, name: str, price: float, stock: int):
        # variable / type data: name (str), price (float), stock (int)
        self.name = name
        self.price = price
        self.stock = stock

    def value(self) -> float:
        """Nilai total item = price * stock"""
        return self.price * self.stock

class PromoItem(Item):
    """Contoh inheritance: Item yang punya diskon."""
    def __init__(self, name: str, price: float, stock: int, discount_percent: float):
        super().__init__(name, price, stock)  # constructor parent dipanggil
        self.discount = discount_percent

    def final_price(self) -> float:
        return self.price * (1 - self.discount / 100)

    def value(self) -> float:
        return self.final_price() * self.stock

class Inventory:
    """Manages list of items. Menggunakan list (array) untuk menyimpan Item."""
    def __init__(self):
        self._items: List[Item] = []   # array/list menyimpan objek Item

    def add_item(self, name: str, price: float, stock: int, discount: Optional[float] = None) -> str:
        """Tambah item baru atau update stok jika nama sama (case-insensitive)."""
        key = name.strip().lower()
        # loop + pengkondisian untuk cek apakah sudah ada
        for it in self._items:   # perulangan (loop)
            if it.name.strip().lower() == key:
                it.stock += stock          # update stok
                it.price = price           # update harga ke input terbaru
                return "update"

        # jika belum ada, buat object sesuai ada discount atau tidak
        if discount is not None:
            self._items.append(PromoItem(name, price, stock, discount))
        else:
            self._items.append(Item(name, price, stock))
        return "new"

    def remove_item(self, name: str) -> bool:
        """Hapus seluruh item berdasarkan nama. Kembalikan True jika berhasil."""
        key = name.strip().lower()
        for it in self._items:
            if it.name.strip().lower() == key:
                self._items.remove(it)
                return True
        return False

    def reduce_stock(self, name: str, amount: int) -> str:
        """
        Kurangi stok sejumlah amount dari item tertentu.
        Return message: "ok", "not_found", "not_enough".
        """
        key = name.strip().lower()
        for it in self._items:
            if it.name.strip().lower() == key:
                if amount <= 0:
                    return "invalid_amount"
                if amount > it.stock:
                    return "not_enough"
                it.stock -= amount
                return "ok"
        return "not_found"

    def list_items(self) -> List[Item]:
        """Kembalikan salinan daftar item (loop internal saat pemanggilan)."""
        return list(self._items)

    def find_item(self, name: str) -> Optional[Item]:
        key = name.strip().lower()
        for it in self._items:
            if it.name.strip().lower() == key:
                return it
        return None

    def total_value(self) -> float:
        """Jumlahkan nilai semua item (memanggil method value pada tiap item)."""
        total = 0.0
        for it in self._items:            # loop untuk agregasi
            total += it.value()
        return total

    def clear_form(self):
        self.e_name.delete(0, "end")
        self.e_price.delete(0, "end")
        self.e_stock.delete(0, "end")
        self.e_discount.delete(0, "end")
