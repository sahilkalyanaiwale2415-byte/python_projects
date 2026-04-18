import webbrowser, sys, pyperclip
if len(sys.argv)>1 : # check whether address is written or not
    address = " ".join(sys.argv[1:])# get address from coomand line
else:
    address = pyperclip.paste() # copy adreess from clipboared
    url = "https://www.google.com/maps"
    webbrowser.open("https://www.google.com/maps",address)
