IMPORTANT THE CODE WILL NOT RUN UNTIL YOU DO THIS

Create a "privateconstants.py" in the root folder (this is ignored via git)

Copy and paste the following seven lines into privateconstants.py, and fill in each line between the ""s:


mushhost = "" #website of the mush/mud host (ex: worldofwarcraft.com)

mushport = "" #Port number used to connect to the mush/mud host (ex: 3333)

authcode = "" #A unique string, used to authenticate messages sent via the bridge. Treat this like a password! 

mushuser = "" #Your username for connecting to the mush/mud host (usually your charactername)

mushpass = "" #Your password for connecting to the mush/mud host

startmessage = "COMMAND MATERIA: " #A string that's sent whenever your bridge sends a command via loudmessage() or replymessage(). Not sent with cleanmessage().

bridge = "" #The unique ID of your bridge (see main for instructions)


Make sure not to share that file, because it's got your gosh-dang MUSH charbit password in it!

You must also create an object that serves as the MUSH bridge!

First: Enter these three commands in your MUSH window

@create <name of your bridge>

@lock <name of your bridge> == me

@set <name of your bridge> = !nocommand

Next, get the ID number of your bridge.

In your MUSH window, look at your bridge. Its ID number is 3-5 digits and preceded by a hashtag (#), not including any alphabetic characters at the end.

For example, for "TemporaryTestThing(#4093T)" the ID number is "4093". It is always an integer (whole number).

Open your privateconstants.py and set your bridge variable to your bridge's ID number. This is needed for your bridge to send messages to its room!*

*Actually it's your charbit sending the message to the bridge's room but don't worry about that.

Finally, set up some commands. Use this format for a simple command:

&CMD_<name of command>_COMMAND <name of your bridge>=$#<input command>:@pemit #<your character's ID number>=<your secret authcode>-COMMAND:EXECUTEDBY=\[%#\] COMMAND=\[<name of your command>\] ARG=\[%0\]

... filling in all the <>'s as appropriate of course

For a command with arguments add a * after the input command, like this:

&CMD_<name of command>_COMMAND <name of your bridge>=$#<input command> *:@pemit #<your character's ID number>=<your secret authcode>-COMMAND:EXECUTEDBY=\[%#\] COMMAND=\[<name of your command>\] ARG=\[%0\]
