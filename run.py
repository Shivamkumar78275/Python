from multiprocessing import Process
import os

def run_app1():
    os.system("python login.py")

def run_app2():
    os.system("python account_department.py")

def run_app3():
    os.system("python book_instore.py")

def run_app4():
    os.system("python book_list.py")

def run_app5():
    os.system("python cart_item.py")

def run_app6():
    os.system("python category.py")

def run_app7():
    os.system("python invoice_item.py")

def run_app8():
    os.system("python invoice.py")

def run_app9():
    os.system("python manager.py")

def run_app10():
    os.system("python member_order.py")

def run_app11():
    os.system("python member.py")

def run_app12():
    os.system("python member_orderitem.py")

def run_app13():
    os.system("python order_to_publisher.py")

def run_app14():
    os.system("python order_top_item.py")

def run_app15():
    os.system("python publisher.py")

def run_app16():
    os.system("python shoppingcart.py")


def run_app17():
    os.system("python register.py")

def run_app18():
    os.system("python special_search.py")


if __name__ == "__main__":
    p1 = Process(target=run_app1)
    p2 = Process(target=run_app2)
    p3 = Process(target=run_app3)
    p4 = Process(target=run_app4)
    p5 = Process(target=run_app5)
    p6 = Process(target=run_app6)
    p7 = Process(target=run_app7)
    p8 = Process(target=run_app8)
    p9 = Process(target=run_app9)
    p10 = Process(target=run_app10)
    p11 = Process(target=run_app11)
    p12 = Process(target=run_app12)
    p13 = Process(target=run_app13)
    p14 = Process(target=run_app14)
    p15 = Process(target=run_app15)
    p16 = Process(target=run_app16)
    p17 = Process(target=run_app17)
    p18 = Process(target=run_app18)
    p1.start()
    p2.start()
    p3.start()
    p4.start()
    p5.start()
    p6.start()
    p7.start()
    p8.start()
    p9.start()
    p10.start()
    p11.start()
    p12.start()
    p13.start()
    p14.start()
    p15.start()
    p16.start()
    p17.start()
    p18.start()

    p1.join()
    p2.join()
    p3.join()
    p4.join()
    p5.join()
    p6.join()
    p7.join()
    p8.join()
    p9.join()
    p10.join()
    p11.join()
    p12.join()
    p13.join()
    p14.join()
    p15.join()
    p16.join()
    p17.join()
    p18.join()