from bisect import bisect_left, bisect_right

class MyCalendar:
    
    def __init__(self):
        self.bookings = []

    def book(self, startTime: int, endTime: int) -> bool:
        start_idx = bisect_right(self.bookings, startTime)
        end_idx = bisect_left(self.bookings, endTime)

        if start_idx % 2 != 0 or start_idx != end_idx:
            return False
        self.bookings[start_idx:start_idx] = [startTime, endTime]
        return True



# Your MyCalendar object will be instantiated and called as such:
# obj = MyCalendar()
# param_1 = obj.book(startTime,endTime)