from regex_fsm import RegexFSM, StartState

def test(pattern, string, expected):
    StartState.next_states = []
    result = RegexFSM(pattern).check_string(string)
    if result == expected:
        status = "PASS"
    else:
        status = "FAIL"

    print(f"[{status}] '{pattern}' vs '{string}' -> {result}")


if __name__ == "__main__":
    test("a*4.+hi",  "aaaaaa4uhi", True)
    test("a*4.+hi",  "4uhi",       True)
    test("a*4.+hi",  "meow",       False)
    test("hello",    "hello",      True)
    test("hello",    "hell",       False)
    test("h.llo",    "hallo",      True)
    test("a*b",      "b",          True)
    test("a*b",      "aaab",       True)
    test("a*b",      "c",          False)
    test("a+b",      "ab",         True)
    test("a+b",      "b",          False)
    test("1+0",      "11110",      True)
    test(".*end",    "theend",     True)
    test(".*end",    "ending",     False)
    test("p.thon",   "python",     True)
