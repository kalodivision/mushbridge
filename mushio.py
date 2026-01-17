import telnetlib

class MushConnection(telnetlib.Telnet):
    def __init__(self, host, port, bridge, authcode, startmessage):
        super().__init__(host, port)
        self.__authcode = authcode
        self.bridge = bridge
        self.startmessage = startmessage

    def loudmessage(self, reply):
        reply = f"@remit [loc(#{self.bridge})]={self.startmessage}{reply}\n"
        print('Sending reply: ' + reply)
        self.write(reply.encode("utf-8"))

    def replymessage(self, target, reply):
        reply = f"@pemit {target}={self.startmessage}{reply}\n"
        print('Sending reply: ' + reply)
        self.write(reply.encode("utf-8"))

    def cleanmessage(self, reply):
        reply = f"@remit [loc(#{self.bridge})]={reply}\n"
        print('Sending reply: ' + reply)
        self.write(reply.encode("utf-8"))
    
    def authenticate(self, response):
        if response.startswith(self.__authcode):
            with open("inputlog.txt", "a") as file:
                file.write(response)
        return response.startswith(self.__authcode)
    
    def parsecommand(self, response):
        parts = response.split(" ",2)
        executed_by = parts[0].split("=")[1].strip("[]")
        command = parts[1].split("=")[1].strip("[]")
        arg = parts[2].split("=")[1].replace("\n", "").replace("\r", "").strip("[]")
        return (executed_by, command, arg)
    