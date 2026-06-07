from functools import reduce
product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]

def display_product(product_list):


    template = 'Ma: {id:<10} | Ten: {product_name:<20} | Gia: {price:,} VND | Rating {rating}*'

    for product in product_list:
        try:

            product = product.split('-')
            product_dict = {
                'id': product[0],
                'product_name': product[1],
                'price' : int(product[2]),
                'rating' : product[3]
            }

            print(template.format_map(product_dict))

        except IndexError:
            print(f"Lỗi: '{product}' thiếu thông tin.")
        except ValueError:
            print(f"Lỗi: '{product}' có giá hoặc rating không hợp lệ.")

def sort_product():

    product_list.sort(key= lambda product:(
        -float(product.split('-')[3]),
        int(product.split('-')[2])
    ))


def calc_total():

    price_list = [int(product.split('-')[2]) for product in product_list]

    return reduce(lambda x, y: x + y, price_list)

if __name__ == '__main__':
    while True:

        print('''
============= E-COMMERCE ANALYTICS =============
1. Hiển thị tem nhãn sản phẩm (format_map & F-String)
2. Sắp xếp sản phẩm thông minh (sort key)
3. Tính tổng giá trị kho hàng (reduce)
4. Đóng hệ thống
================================================
''')
        

        choice = int(input('Chọn chức năng (1-4): '))

        match choice:

            case 1:
                display_product(product_list)

            case 2:
                sort_product()

            case 3:
                print('--- TỔNG GIÁ TRỊ KHO ---')
                print(f'Tổng giá trị các mặt hàng hiện tại là: {calc_total():,} VND.')

            case 4:
                print('Thoat chuong trinh...')
                break