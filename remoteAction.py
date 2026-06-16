
HOST   = "10.60.7.150"
PORT   = 22
USER   = "root"
PASSWD = ""  
SSHKEY = "" 
            
from hyload.tools.remoteop import RemoteOp
ro = RemoteOp(HOST,PORT,USER, PASSWD, SSHKEY)  
ro.remoteCmd(
'cd hyload_sysmon ; nohup python sysmon/SysInfoRecord.py &> /dev/null&'
)        
ro.remoteCmd(
'cd hyload_sysmon && chmod +x sysmon/*.sh && sysmon/showSysInfoRecord.sh'
)
