import subprocess

def test_script_output(inp_str, out_str):
    with open('input2.txt', 'w') as f:
        f.write(inp_str)
    output = subprocess.check_output(["python3", "1.py"])
    assert output == (out_str + '\n').encode()

test_script_output('?g', '1')
test_script_output('??', '1')
test_script_output('b?o??', '3')
test_script_output('?yo', '2')
test_script_output('??g???', '1')
test_script_output('?bo?', '2')
test_script_output('??og??og', '2')
test_script_output('?rro?g?', '5')
test_script_output('g??g???', '1')
test_script_output('orgy', '4')
test_script_output('v??vbgoo', '8')
test_script_output('?rg????y', '4') # i. e. 'yrrg' -> 'rrgyrrgy'
test_script_output('gb???o?b', '3')
test_script_output('??rgobb', '5')
test_script_output('?????byy', '3')
test_script_output('yo??o??b', '5')
test_script_output('??g??b', '2')

print("All assertions passed!")
