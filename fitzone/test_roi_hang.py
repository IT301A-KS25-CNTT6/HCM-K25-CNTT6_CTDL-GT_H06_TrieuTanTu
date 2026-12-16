"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục fitzone: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_hoi_vien_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("HV01")
    q.enqueue("HV02")
    q.enqueue("HV03")

    assert q.roi_hang("HV03") is True
    q.enqueue("HV04")

    assert q.to_list() == ["HV01", "HV02", "HV04"]
    assert q.size() == 3


def test_roi_hoi_vien_dau_hang():
    q = LinkedQueue()
    q.enqueue("HV01")
    q.enqueue("HV02")

    assert q.roi_hang("HV01") is True
    assert q.dequeue() == "HV02"
    assert q.size() == 0