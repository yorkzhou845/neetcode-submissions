class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []#holds numbers
        o = {"+", "-", "*", "/"}

        for token in tokens:
            if token not in o:
                stack.append(int(token))
                continue
            n2 = int(stack.pop())
            n1 = int(stack.pop())
            match token:
                case "+":
                    stack.append(n1+n2)
                case "-":
                    stack.append(n1-n2)
                case "*":
                    stack.append(n1*n2)
                case "/":
                    stack.append(int(n1/n2))#true division
            
        return stack[0]
                    
                    