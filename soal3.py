a = int ( input ( "Masukkan angka pertama dari seri: " ) ) 
b = int ( input ( "Masukkan angka kedua dari seri: " ) ) 
n = int ( input ( "Masukkan jumlah suku yang dibutuhkan: " ) ) 
print ( a , b , end = " " ) 
while ( n - 2 ) :
    c = a + b
    a = b
    b = c
    print ( c , end = " " ) 
    n = n- 1