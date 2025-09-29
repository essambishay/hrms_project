from zk import ZK

ip = "100.93.238.114"
port = 4370

zk = ZK(ip, port=port, timeout=5)
try:
    conn = zk.connect()
    if conn:
        print("✅ الاتصال ناجح!")
        print("الماك:", conn.get_mac())
        print("النظام:", conn.get_firmware_version())
        conn.disconnect()
    else:
        print("❌ فشل الاتصال")
except Exception as e:
    print("❌ خطأ:", e)