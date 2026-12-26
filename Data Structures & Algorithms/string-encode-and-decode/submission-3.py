class Solution:

    SPECIAL_CHAR = "$"

    def encode(self, strs: List[str]) -> str:
        ret_str = ""

        for cell in strs:
            ret_str += str(len(cell)) + self.SPECIAL_CHAR + cell

        return ret_str
        

    def decode(self, s: str) -> List[str]:
        saved_str = s
        ret_list = []

        while (saved_str != ""):
            for i, char in enumerate(saved_str):
                if char == self.SPECIAL_CHAR:
                    str_len = int(saved_str[:i]) # check if +1 is needed
                    saved_str = saved_str[i+1:]
                    break

            ret_list.append(saved_str[:str_len])
            saved_str = saved_str[str_len:]
        

        return ret_list