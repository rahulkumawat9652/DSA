class solve:
    def solve(self,index,flag,number,result):
        if index >= len(number):
            result.append(" ".join(number))
            return
        number[index] = "0"
        self.solve(index+1 ,True,number,result)
        if flag == True:
            number[index] = "1"
            self.solve(index+1 ,False,number,result)
        number[index] = "0"
    def generateBinarystrings(self,n):
        number = ["0"]*n
        result = []
        self.solve(0,True,number,result)
        return result
s1 = solve()
print(s1.generateBinarystrings(3))