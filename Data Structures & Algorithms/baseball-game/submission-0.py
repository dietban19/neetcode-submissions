class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record = []
        sum = 0

        for i in range(len(operations)):
            if operations[i] == '+':
                # print("add", i)
                record.append(record[-1]+record[-2])
                sum += record[-1]

            elif operations[i] == 'D':
                # print(record[i])
                record.append(record[-1]*2)
                sum += record[-1]
                
            elif operations[i] == 'C':
                sum -= record.pop()
            else:
                record.append(int(operations[i]))
                sum += int(operations[i])
        print(record)
        
        return sum

        