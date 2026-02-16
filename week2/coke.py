balance = 50

def main():
   while balance > 0:
      print(f"Amount Due: {balance}")
      coin = int(input("Insert Coin: "))
      balance = balance - coin
      
   print(f"Change owed: {-balance}")


main()