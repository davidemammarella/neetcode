class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        
        sa = collections.deque(sandwiches)
        st = collections.deque(students)

        for _ in range(len(sa)):
            count=0
            while len(st) > 0:
                if count==len(st):
                    break
                if sa[0]==st[0]:
                    sa.popleft()
                    st.popleft()
                else:
                    end = st.popleft()
                    st.append(end)
                    count+=1
        
        return len(st)