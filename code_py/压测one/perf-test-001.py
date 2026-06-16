from hyload import *
import time
Stats.start() # to show stats on console and GUI.
#API压力测试
#  ---------- define testing below   ----------

# User behavior function
def login(client,username):
    
    print('发送请求from hyload import *')
    response = client.send(#用客户端发送登录请求
        'POST',
        'http://127.0.0.1/api/mgr/signin',
        # HTTP body of x-www-form-urlencoded format
        data={
            'username':username,
            'password':88888888
        },
        #debug = True # 打印http消息
    )
    if response.status_code != 200:
        Stats.one_error("登录响应失败")
        TestLogger.write(f"登录用户:{username}出现问题，响应码为"+str(response.status_code))
    if response.json()['ret'] != 0:
        Stats.one_error("登录ret失败")
        TestLogger.write(f"登录用户:{username}出现问题，ret为"+str(response.json()['ret']))
    if response.response_time > 5000:
        Stats.one_error("登录响应时间过长")
        TestLogger.write(f"登录用户:{username}出现问题，响应时间为"+str(response.response_time))

def add_customer(client,username):
    data = {
            "name":"日照市桥西医院",
            "phonenumber":"13345679934",
            "address":"日照市桥西医院北路"
    }

    response = client.send(#添加客户
        'POST',
        'http://127.0.0.1/api/mgr/customers',
        # HTTP body of x-www-form-urlencoded format
        json={
        "action":"add_customer",
        "data" : data
        },
        #debug = True # 打印http消息
    )
    cid = response.json()['id']
    respon = client.send(#列出客户
        'GET',
        'http://127.0.0.1/api/mgr/customers',
        params={
        'action':'list_customer',
        'pagesize' : 10,
        'pagenum' : 1
    }
    )
    result = respon.json()
    if response.status_code != 200:
        Stats.one_error("添加客户响应失败")
        TestLogger.write(f"添加客户用户:{username}出现问题，响应码为"+str(response.status_code))
    if response.json()['ret'] != 0:
        Stats.one_error("添加客户ret不为0")
        TestLogger.write(f"添加客户用户:{username}出现问题，ret为"+str(response.json()['ret']))
    id_list = [item['id'] for item in result['retlist']]
    if cid not in id_list:
        Stats.one_error("添加用户id并没有存在")
        TestLogger.write(f"id:{cid}不存在于客户列表中")
    if response.response_time > 5000:
        Stats.one_error("添加客户响应时间过长")
        TestLogger.write(f"添加客户用户:{username}出现问题，响应时间为"+str(response.response_time)) 
    return cid
def custmer_del(client,username,cid):
    response = client.send(#删除客户
        'DELETE',
        'http://127.0.0.1/api/mgr/customers',
        # HTTP body of x-www-form-urlencoded format
        json={
        "action":"del_customer",
        "id" : cid
        },
        #debug = True # 打印http消息
    )
    if response.status_code != 200:
        Stats.one_error("删除客户响应失败")
        TestLogger.write(f"删除客户用户:{username}出现问题，响应码为"+str(response.status_code))
    if response.json()['ret'] != 0:
        Stats.one_error("删除客户ret不为0")
        TestLogger.write(f"删除客户用户:{username}出现问题，ret为"+str(response.json()['ret']))
    if response.response_time > 5000:
        Stats.one_error("删除客户响应时间过长")
        TestLogger.write(f"删除客户用户:{username}出现问题，响应时间为"+str(response.response_time))
def custmer_list(client,username):
    print('获取消息list_customer >>>')
    params_list_customer = {
        'action':'list_customer',
        'pagesize' : 10,
        'pagenum' : 1
    } 

    response = client.send(#列出客户
        'GET',
        'http://127.0.0.1/api/mgr/customers',
        params=params_list_customer,
        #debug = True
    )
    if response.status_code != 200:
        Stats.one_error("列出客户响应失败")
        TestLogger.write(f"列出客户用户:{username}出现问题，响应码为"+str(response.status_code))
    if response.json()['ret'] != 0:
        Stats.one_error("列出客户ret不为0")
        TestLogger.write(f"列出客户用户:{username}出现问题，ret为"+str(response.json()['ret']))
    if response.response_time > 5000:
        Stats.one_error("列出客户响应时间过长")
        TestLogger.write(f"列出客户用户:{username}出现问题，响应时间为"+str(response.response_time))
def mendition_list(client,username):
    params_list_medicine = {
        'action':'list_medicine',
        'pagesize' : 10,
        'pagenum' : 1
    }
    response = client.send(#列出药品
        'GET',
        'http://127.0.0.1/api/mgr/medicines',
        params=params_list_medicine,
        #debug = True
    )
    if response.status_code != 200:
        Stats.one_error("列出药品响应失败")
        TestLogger.write(f"列出药品用户:{username}出现问题，响应码为"+str(response.status_code))
    if response.json()['ret'] != 0:
        Stats.one_error("列出药品ret不为0")
        TestLogger.write(f"列出药品用户:{username}出现问题，ret为"+str(response.json()['ret']))
    if response.response_time > 5000:
        Stats.one_error("列出药品响应时间过长")
        TestLogger.write(f"列出药品用户:{username}出现问题，响应时间为"+str(response.response_time))
def add_mendition(client,username):
    response = client.send(#添加药品
        'POST',
        'http://127.0.0.1/api/mgr/medicines',
        # HTTP body of x-www-form-urlencoded format
            json={
            "action":"add_medicine",
            "data":{
                "name": "青霉素",
                "desc": "青霉素 国字号",
                "sn": "099877883837"
            }
        }
        #debug = True # 打印http消息
    )
    mid = response.json()['id']
    if response.status_code != 200:
        Stats.one_error("添加药品响应失败")
        TestLogger.write(f"添加药品用户:{username}出现问题，响应码为"+str(response.status_code))
    if response.json()['ret'] != 0:
        Stats.one_error("添加药品ret不为0")
        TestLogger.write(f"添加药品用户:{username}出现问题，ret为"+str(response.json()['ret']))
    if response.response_time > 5000:
        Stats.one_error("添加药品响应时间过长")
        TestLogger.write(f"添加药品用户:{username}出现问题，响应时间为"+str(response.response_time))
    return mid
def mendition_del(client,username,mid):
    response = client.send(#删除药品
        'DELETE',
        'http://127.0.0.1/api/mgr/medicines',
        json = {
            "action":"del_medicine",
            "id": mid
        }
        )
    if response.status_code != 200:
        Stats.one_error("删除药品信息失败")
        TestLogger.write(f"用户{username}删除药品信息失败，响应码为"+str(response.status_code))
    if response.json()['ret'] != 0:
        Stats.one_error(f"用户{username}删除药品信息失败，返回ret为{response.json()['ret']}")
        TestLogger.write(f"用户{username}删除药品信息失败，返回ret为{response.json()['ret']}")
    if response.response_time > 5000:
        Stats.one_error(f"用户{username}删除药品信息响应时间为{response.response_time}")
        TestLogger.write(f"用户{username}删除药品信息响应时间为{response.response_time}")
        
        
def order_list(client,username):
    para_list_order = {
        'action':'list_order',
        'pagesize' : 10,
        'pagenum' : 1
        }
    response = client.send(#列出订单
        'GET',
        'http://127.0.0.1/api/mgr/orders',
        # HTTP body of x-www-form-urlencoded format
            params=para_list_order,
        #debug = True # 打印http消息
    )
    if response.status_code != 200:
        Stats.one_error("列出订单响应失败")
        TestLogger.write(f"列出订单用户:{username}出现问题，响应码为"+str(response.status_code))
    if response.json()['ret'] != 0:
        Stats.one_error("列出订单ret不为0")
        TestLogger.write(f"列出订单用户:{username}出现问题，ret为"+str(response.json()['ret']))
    if response.response_time > 5000:
        Stats.one_error("列出订单响应时间过长")
        TestLogger.write(f"列出订单用户:{username}出现问题，响应时间为"+str(response.response_time))
def add_order(client,username,cid,mid):
    response = client.send(#添加订单
        'POST',
        'http://127.0.0.1/api/mgr/orders',
        # HTTP body of x-www-form-urlencoded format
                json={
        "action":"add_order",
        "data":{
            "name":"日照市桥西医院订单002",
            "customerid":cid,
            "medicinelist":[
                {"id":mid,"amount":"50","name":"青霉素"}
            ]
        }
    },
        #debug = True # 打印http消息
    )
    order_id = response.json()['id']
    if response.status_code != 200:
        Stats.one_error("添加订单响应失败")
        TestLogger.write(f"添加订单用户:{username}出现问题，响应码为"+str(response.status_code))
    if response.json()['ret'] != 0:
        Stats.one_error("添加订单ret不为0")
        TestLogger.write(f"添加订单用户:{username}出现问题，ret为"+str(response.json()['ret']))
    if response.response_time > 5000:
        Stats.one_error("添加订单响应时间过长")
        TestLogger.write(f"添加订单用户:{username}出现问题，响应时间为"+str(response.response_time))
    return order_id
def order_del(client,username,oid):
    response = client.send(#删除订单
        'DELETE',
        'http://127.0.0.1/api/mgr/orders',
        json = {
            "action":"delete_order",
            "id":oid
        }
        )
    if response.status_code != 200:
        Stats.one_error("删除订单响应失败")
        TestLogger.write(f"删除订单用户:{username}出现问题，响应码为"+str(response.status_code))
    if response.json()['ret'] != 0:
        Stats.one_error("删除订单ret不为0")
        TestLogger.write(f"删除订单用户:{username}出现问题，ret为"+str(response.json()['ret']))
    if response.response_time > 5000:
        Stats.one_error("删除订单响应时间过长")
        TestLogger.write(f"删除订单用户:{username}出现问题，响应时间为"+str(response.response_time))
def modify_custmers(client,username,cid):
    response = client.send(#修改客户
        'PUT',
        'http://127.0.0.1/api/mgr/customers',
        json = {
            "action":"modify_customer",
            "id":cid,
            "newdata":{
                "name":"烟台市桥西医院客户002",
                "phonenumber":"13800138000",
                "address":"烟台市111号"
            }
        }
        )
    if response.status_code != 200:
        Stats.one_error("修改客户响应失败")
        TestLogger.write(f"修改客户用户:{username}出现问题，响应码为"+str(response.status_code))
    if response.json()['ret'] != 0:
        Stats.one_error("修改客户ret不为0")
        TestLogger.write(f"修改客户用户:{username}出现问题，ret为"+str(response.json()['ret']))
def modify_mendition(client,username,mid):
    response = client.send(#修改药品
        'PUT',
        'http://127.0.0.1/api/mgr/medicines',
        json = {
            "action":"modify_medicine",
            "id":mid,
            "newdata":{
                "name":"阿莫西林",
                "desc":"阿莫西林 国字号",
                "sn": "0998790683837"
            }
        }
        )
    if response.status_code != 200:
        Stats.one_error("修改药品响应失败")
        TestLogger.write(f"修改药品用户:{username}出现问题，响应码为"+str(response.status_code))
    if response.json()['ret'] != 0:
        Stats.one_error("修改药品ret不为0")
        TestLogger.write(f"修改药品用户:{username}出现问题，ret为"+str(response.json()['ret']))
def behavior1(username): 
    client = HttpClient()#创建客户端
    login(client,username)
    sleep(0.5)
    cid = add_customer(client,username)
    sleep(0.5)
    custmer_list(client,username)
    sleep(0.5)
    modify_custmers(client,username,cid)
    sleep(0.5)
    custmer_list(client,username)
    sleep(0.5)
    mid = add_mendition(client,username)
    sleep(0.5)
    mendition_list(client,username)
    sleep(0.5)
    modify_mendition(client,username,mid)
    sleep(0.5)
    mendition_list(client,username)
    sleep(0.5)
    oid = add_order(client,username,cid,mid)
    sleep(0.5) 
    order_list(client,username)
    sleep(0.5)
    order_del(client,username,oid)
    sleep(0.5)
    custmer_del(client,username,cid)
    sleep(0.5)
    mendition_del(client,username,mid)


# 启动协成，并生成客户端
for i in range(100):
    username='byhy'+str((i%10)+1)
    # run user behavior function in hyload task (a greenlet)
    run_task(behavior1, username)
    sleep(0.5)
    
     

# wait for all hyload tasks to end
wait_for_tasks_done()
