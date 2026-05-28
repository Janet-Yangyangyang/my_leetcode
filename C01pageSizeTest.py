pagesize = 300
page_batch = 10
page_now = int(input())
page_start = page_now - page_batch//2
page_start = page_start if page_start >=0 else 0 
page_end = page_start + page_batch
page_end = page_end if page_end <= pagesize else pagesize


for i in range(page_start, page_end+1):
    print(i)