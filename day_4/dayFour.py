with open("input.txt", 'r') as f:
    barcodes = [line.rstrip() for line in f]
long_barcode = ["".join(x for x in barcodes)]

def list_barcodes(barcodes: list[int], operations=0):
    for b in barcodes:
        for k in range(1, len(b)+1):
            pattern = ['?'] * k
            valid = True
            for i in range(len(b)):
                if b[i] != '?':
                    if pattern[i%k] == '?':
                        pattern[i%k] = b[i]
                    elif pattern[i%k] != b[i]:
                        valid = False 
                        break
            if valid:
                operations += k
                break
    print(operations)

list_barcodes(barcodes)
list_barcodes(long_barcode)
