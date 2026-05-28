branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000] 
target_achieved = [True, True, False, True, False] 

while True:
    choice = input( """
===== HE THONG QUAN LY DOANH THU HIGHLANDS =====
1. Hien thi bao cao doanh thu tong hop
2. Thong ke chi nhanh Cao nhat / Thap nhat
3. Loc danh sach co so kem  
4. Thoat chuong trinh
===============================================
"""
    'Nhap lua chon cua ban (1-4):'
    )


    match choice:
        case "1":
            print('BAO CAO DOANH THU')
            print(f'{'ten co so':<30}| {'doanh thu':<15}|  {'trang thai':<10}')

            for i, branch in enumerate(branch_names):
                print(f'{branch:<30}| {daily_revenues[i]:<15}| {'Dat' if target_achieved else'khong dat':<10}')

                print('-' * 65)
                print(f'tong doanh thu: {sum(daily_revenues)} VND')

        case '2':
            
            max_revenue = max(daily_revenues)
            min_revenue = min(daily_revenues)

            max_index = daily_revenues.index(max_revenue)
            min_index = daily_revenues.index(min_revenue)

            max_branch = branch_names[max_index]
            min_branch = branch_names[min_index]
            print(f''' ==== THONG KE NOI BAT 
                  Co so co doanh thu cao nhat:{max_branch} ({max_revenue}) VND
                  co so doanh thu thap nhat: {min_branch}  ({min_revenue}) VnD

''')
            
        case '3':
            failed_branches = []
            for i, branch in enumerate(branch_names):
                if(not target_achieved[i]):
                    failed_branches.append(branch)
            print('=== DANH SACH CO SO KEM ===')
            if failed_branches:
                for branch in failed_branches:
                    print(f'- {branch}')
            else:
                print("Tat ca co so deu dat chi tieu.")
        case "4":
            print('thoat')
            break
        case _:
            print('[Loi] Lua chon khong hop le, vui long nhap lai so tu 1 den 4!')
      
    
        
