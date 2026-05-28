# Danh sách đơn hàng ban đầu 
express_order = ["GE101","GE102-WRONG","GE103-CANCEL"]
# Thêm đơn hàng mới vào cuối danh sách 
express_order.append("GE104")
# Chèn hoả tốc vào đầu danh sách 
express_order.insert(0,"GE100-FAST")
# Sửa mã đơn hàng bị nhập sai 
express_order[2] = "GE102-UPDATED"
# xoá đơn hàng bị khách huỷ
express_order.remove("GE103-CANCEL")
# Lấy đơn hàng đầu tiên ra để bắt đầu giao 
current_order = express_order.pop(0)


print("danh sách đơn hàng còn lại :",express_order)
print("Đơn hàng đang giao :",current_order)