from hyload import *
#针对网站进行压力测试
Stats.start() # to show stats on console and GUI.

#  ---------- define testing below   ----------
def open_web(client):#首页/登录页，不要用户名密码

    # Request #1
    response = client.get(
      'http://127.0.0.1/',
      headers={
        'Accept':'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'Accept-Encoding':'gzip, deflate, br, zstd',
        'Accept-Language':'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Cache-Control':'no-cache',
        'Connection':'keep-alive',
        'Host':'127.0.0.1',
        'Pragma':'no-cache',
        'Sec-Fetch-Dest':'document',
        'Sec-Fetch-Mode':'navigate',
        'Sec-Fetch-Site':'none',
        'Sec-Fetch-User':'?1',
        'Upgrade-Insecure-Requests':'1',
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
        'sec-ch-ua':'"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile':'?0',
        'sec-ch-ua-platform':'"Windows"'
      },
      
    )


    # Request #2
    response = client.get(
      'http://127.0.0.1/mgr/sign.html',
      headers={
        'Accept':'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'Accept-Encoding':'gzip, deflate, br, zstd',
        'Accept-Language':'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Cache-Control':'no-cache',
        'Connection':'keep-alive',
        'Host':'127.0.0.1',
        'Pragma':'no-cache',
        'Sec-Fetch-Dest':'document',
        'Sec-Fetch-Mode':'navigate',
        'Sec-Fetch-Site':'none',
        'Sec-Fetch-User':'?1',
        'Upgrade-Insecure-Requests':'1',
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
        'sec-ch-ua':'"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile':'?0',
        'sec-ch-ua-platform':'"Windows"'
      },
      
    )


    # Request #3 - removed (external domain, not needed)


    # Request #4
    response = client.get(
      'http://127.0.0.1/cdnjs/twitter-bootstrap/3.3.7/css/bootstrap.min.css',
      headers={
        'Accept':'text/css,*/*;q=0.1',
        'Accept-Encoding':'gzip, deflate, br, zstd',
        'Accept-Language':'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Cache-Control':'no-cache',
        'Connection':'keep-alive',
        'Host':'127.0.0.1',
        'Pragma':'no-cache',
        'Referer':'http://127.0.0.1/mgr/sign.html',
        'Sec-Fetch-Dest':'style',
        'Sec-Fetch-Mode':'no-cors',
        'Sec-Fetch-Site':'same-origin',
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
        'sec-ch-ua':'"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile':'?0',
        'sec-ch-ua-platform':'"Windows"'
      },
      
    )


    # Request #5
    response = client.get(
      'http://127.0.0.1/cdnjs/font-awesome/4.7.0/css/font-awesome.css',
      headers={
        'Accept':'text/css,*/*;q=0.1',
        'Accept-Encoding':'gzip, deflate, br, zstd',
        'Accept-Language':'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Cache-Control':'no-cache',
        'Connection':'keep-alive',
        'Host':'127.0.0.1',
        'Pragma':'no-cache',
        'Referer':'http://127.0.0.1/mgr/sign.html',
        'Sec-Fetch-Dest':'style',
        'Sec-Fetch-Mode':'no-cors',
        'Sec-Fetch-Site':'same-origin',
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
        'sec-ch-ua':'"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile':'?0',
        'sec-ch-ua-platform':'"Windows"'
      },
      
    )


    # Request #6
    response = client.get(
      'http://127.0.0.1/cdnjs/ionicons/2.0.0/css/ionicons.min.css',
      headers={
        'Accept':'text/css,*/*;q=0.1',
        'Accept-Encoding':'gzip, deflate, br, zstd',
        'Accept-Language':'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Cache-Control':'no-cache',
        'Connection':'keep-alive',
        'Host':'127.0.0.1',
        'Pragma':'no-cache',
        'Referer':'http://127.0.0.1/mgr/sign.html',
        'Sec-Fetch-Dest':'style',
        'Sec-Fetch-Mode':'no-cors',
        'Sec-Fetch-Site':'same-origin',
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
        'sec-ch-ua':'"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile':'?0',
        'sec-ch-ua-platform':'"Windows"'
      },
      
    )


    # Request #7
    response = client.get(
      'http://127.0.0.1/cdnjs/admin-lte/2.4.8/css/AdminLTE.min.css',
      headers={
        'Accept':'text/css,*/*;q=0.1',
        'Accept-Encoding':'gzip, deflate, br, zstd',
        'Accept-Language':'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Cache-Control':'no-cache',
        'Connection':'keep-alive',
        'Host':'127.0.0.1',
        'Pragma':'no-cache',
        'Referer':'http://127.0.0.1/mgr/sign.html',
        'Sec-Fetch-Dest':'style',
        'Sec-Fetch-Mode':'no-cors',
        'Sec-Fetch-Site':'same-origin',
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
        'sec-ch-ua':'"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile':'?0',
        'sec-ch-ua-platform':'"Windows"'
      },
      
    )


    # Request #8
    response = client.get(
      'http://127.0.0.1/cdnjs/jquery/3.5.1/jquery.min.js',
      headers={
        'Accept':'*/*',
        'Accept-Encoding':'gzip, deflate, br, zstd',
        'Accept-Language':'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Cache-Control':'no-cache',
        'Connection':'keep-alive',
        'Host':'127.0.0.1',
        'Pragma':'no-cache',
        'Referer':'http://127.0.0.1/mgr/sign.html',
        'Sec-Fetch-Dest':'script',
        'Sec-Fetch-Mode':'no-cors',
        'Sec-Fetch-Site':'same-origin',
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
        'sec-ch-ua':'"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile':'?0',
        'sec-ch-ua-platform':'"Windows"'
      },
      
    )


    # Request #9
    response = client.get(
      'http://127.0.0.1/cdnjs/twitter-bootstrap/3.3.7/js/bootstrap.min.js',
      headers={
        'Accept':'*/*',
        'Accept-Encoding':'gzip, deflate, br, zstd',
        'Accept-Language':'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Cache-Control':'no-cache',
        'Connection':'keep-alive',
        'Host':'127.0.0.1',
        'Pragma':'no-cache',
        'Referer':'http://127.0.0.1/mgr/sign.html',
        'Sec-Fetch-Dest':'script',
        'Sec-Fetch-Mode':'no-cors',
        'Sec-Fetch-Site':'same-origin',
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
        'sec-ch-ua':'"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile':'?0',
        'sec-ch-ua-platform':'"Windows"'
      },
      
    )


    # Request #10
    response = client.get(
      'http://127.0.0.1/cdnjs/twitter-bootstrap/3.3.7/fonts/glyphicons-halflings-regular.woff2',
      headers={
        'Accept':'*/*',
        'Accept-Encoding':'gzip, deflate, br, zstd',
        'Accept-Language':'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Cache-Control':'no-cache',
        'Connection':'keep-alive',
        'Host':'127.0.0.1',
        'Origin':'http://127.0.0.1',
        'Pragma':'no-cache',
        'Referer':'http://127.0.0.1/cdnjs/twitter-bootstrap/3.3.7/css/bootstrap.min.css',
        'Sec-Fetch-Dest':'font',
        'Sec-Fetch-Mode':'cors',
        'Sec-Fetch-Site':'same-origin',
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
        'sec-ch-ua':'"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile':'?0',
        'sec-ch-ua-platform':'"Windows"'
      },
      
    )


    # Request #11
    response = client.get(
      'http://127.0.0.1/hybridaction/zybTrackerStatisticsAction?data=%7B%7D&__callback__=__cb__zybTrackerStatisticsAction__0683b9cb_6458_4b4b_ae21_12d26f844ab5__0',
      headers={
        'Accept':'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'Accept-Encoding':'gzip, deflate, br, zstd',
        'Accept-Language':'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Cache-Control':'no-cache',
        'Connection':'keep-alive',
        'Host':'127.0.0.1',
        'Pragma':'no-cache',
        'Referer':'http://127.0.0.1/mgr/sign.html',
        'Sec-Fetch-Dest':'iframe',
        'Sec-Fetch-Mode':'navigate',
        'Sec-Fetch-Site':'same-origin',
        'Upgrade-Insecure-Requests':'1',
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
        'sec-ch-ua':'"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile':'?0',
        'sec-ch-ua-platform':'"Windows"'
      },
      
    )


    # Request #12 - removed (external domain)
    # Request #13 - removed (external domain)


    # Request #14
    response = client.get(
      'http://127.0.0.1/hybridaction/zybTrackerStatisticsAction?data=%7B%7D&__callback__=__cb__zybTrackerStatisticsAction__8942ab83_f943_4ad6_9090_1a2ee32f5e81__1',
      headers={
        'Accept':'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'Accept-Encoding':'gzip, deflate, br, zstd',
        'Accept-Language':'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Cache-Control':'no-cache',
        'Connection':'keep-alive',
        'Host':'127.0.0.1',
        'Pragma':'no-cache',
        'Referer':'http://127.0.0.1/mgr/sign.html',
        'Sec-Fetch-Dest':'iframe',
        'Sec-Fetch-Mode':'navigate',
        'Sec-Fetch-Site':'same-origin',
        'Upgrade-Insecure-Requests':'1',
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
        'sec-ch-ua':'"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile':'?0',
        'sec-ch-ua-platform':'"Windows"'
      },
      
    )


    # Request #15 - removed (external domain)
    # Request #16 - removed (external domain)


    # Request #17 - removed (external domain)
    # Request #18 - removed (external domain)
    # Request #19 - removed (external domain)


    # Request #20 - removed (external domain)
    # Request #25 - removed (external domain)


    # Request #26-34 - removed (all external domain)

# import HAR file, remove unnecessary requests by yourself
def web_one(client, username):

    # Request #1
    response = client.post(
      'http://127.0.0.1/api/mgr/signin',
      headers={
        'Accept':'*/*',
        'Accept-Encoding':'gzip, deflate, br, zstd',
        'Accept-Language':'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Cache-Control':'no-cache',
        'Connection':'keep-alive',
        'Content-Length':'31',
        'Content-Type':'application/x-www-form-urlencoded; charset=UTF-8',
        'Host':'127.0.0.1',
        'Origin':'http://127.0.0.1',
        'Pragma':'no-cache',
        'Referer':'http://127.0.0.1/mgr/sign.html',
        'Sec-Fetch-Dest':'empty',
        'Sec-Fetch-Mode':'cors',
        'Sec-Fetch-Site':'same-origin',
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
        'X-Requested-With':'XMLHttpRequest',
        'sec-ch-ua':'"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile':'?0',
        'sec-ch-ua-platform':'"Windows"'
      },
      data=fr'''username={username}&password=88888888''',
    )


    # Request #2
    response = client.get(
      'http://127.0.0.1/mgr/index.html',
      headers={
        'Accept':'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'Accept-Encoding':'gzip, deflate, br, zstd',
        'Accept-Language':'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Cache-Control':'no-cache',
        'Connection':'keep-alive',
        'Host':'127.0.0.1',
        'Pragma':'no-cache',
        'Referer':'http://127.0.0.1/mgr/sign.html',
        'Sec-Fetch-Dest':'document',
        'Sec-Fetch-Mode':'navigate',
        'Sec-Fetch-Site':'same-origin',
        'Sec-Fetch-User':'?1',
        'Upgrade-Insecure-Requests':'1',
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
        'sec-ch-ua':'"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile':'?0',
        'sec-ch-ua-platform':'"Windows"'
      },
      
    )


    # Request #3
    response = client.get(
      'http://127.0.0.1/mgr/',
      headers={
        'Accept':'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'Accept-Encoding':'gzip, deflate, br, zstd',
        'Accept-Language':'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Cache-Control':'no-cache',
        'Connection':'keep-alive',
        'Host':'127.0.0.1',
        'Pragma':'no-cache',
        'Referer':'http://127.0.0.1/mgr/sign.html',
        'Sec-Fetch-Dest':'document',
        'Sec-Fetch-Mode':'navigate',
        'Sec-Fetch-Site':'same-origin',
        'Sec-Fetch-User':'?1',
        'Upgrade-Insecure-Requests':'1',
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
        'sec-ch-ua':'"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile':'?0',
        'sec-ch-ua-platform':'"Windows"'
      },
      
    )


    # Request #5
    response = client.get(
      'http://127.0.0.1/cdnjs/twitter-bootstrap/3.3.7/css/bootstrap.min.css',
      headers={
        'Accept':'text/css,*/*;q=0.1',
        'Accept-Encoding':'gzip, deflate, br, zstd',
        'Accept-Language':'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Cache-Control':'no-cache',
        'Connection':'keep-alive',
        'Host':'127.0.0.1',
        'Pragma':'no-cache',
        'Referer':'http://127.0.0.1/mgr/',
        'Sec-Fetch-Dest':'style',
        'Sec-Fetch-Mode':'no-cors',
        'Sec-Fetch-Site':'same-origin',
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
        'sec-ch-ua':'"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile':'?0',
        'sec-ch-ua-platform':'"Windows"'
      },
      
    )


    # Request #6
    response = client.get(
      'http://127.0.0.1/cdnjs/font-awesome/4.7.0/css/font-awesome.css',
      headers={
        'Accept':'text/css,*/*;q=0.1',
        'Accept-Encoding':'gzip, deflate, br, zstd',
        'Accept-Language':'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Cache-Control':'no-cache',
        'Connection':'keep-alive',
        'Host':'127.0.0.1',
        'Pragma':'no-cache',
        'Referer':'http://127.0.0.1/mgr/',
        'Sec-Fetch-Dest':'style',
        'Sec-Fetch-Mode':'no-cors',
        'Sec-Fetch-Site':'same-origin',
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
        'sec-ch-ua':'"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile':'?0',
        'sec-ch-ua-platform':'"Windows"'
      },
      
    )


    # Request #7
    response = client.get(
      'http://127.0.0.1/cdnjs/admin-lte/2.4.8/css/AdminLTE.min.css',
      headers={
        'Accept':'text/css,*/*;q=0.1',
        'Accept-Encoding':'gzip, deflate, br, zstd',
        'Accept-Language':'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Cache-Control':'no-cache',
        'Connection':'keep-alive',
        'Host':'127.0.0.1',
        'Pragma':'no-cache',
        'Referer':'http://127.0.0.1/mgr/',
        'Sec-Fetch-Dest':'style',
        'Sec-Fetch-Mode':'no-cors',
        'Sec-Fetch-Site':'same-origin',
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
        'sec-ch-ua':'"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile':'?0',
        'sec-ch-ua-platform':'"Windows"'
      },
      
    )


    # Request #8
    response = client.get(
      'http://127.0.0.1/cdnjs/admin-lte/2.4.8/css/skins/skin-blue-light.min.css',
      headers={
        'Accept':'text/css,*/*;q=0.1',
        'Accept-Encoding':'gzip, deflate, br, zstd',
        'Accept-Language':'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Cache-Control':'no-cache',
        'Connection':'keep-alive',
        'Host':'127.0.0.1',
        'Pragma':'no-cache',
        'Referer':'http://127.0.0.1/mgr/',
        'Sec-Fetch-Dest':'style',
        'Sec-Fetch-Mode':'no-cors',
        'Sec-Fetch-Site':'same-origin',
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
        'sec-ch-ua':'"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile':'?0',
        'sec-ch-ua-platform':'"Windows"'
      },
      
    )


    # Request #9
    response = client.get(
      'http://127.0.0.1/cdnjs/babel-polyfill/6.9.1/polyfill.min.js',
      headers={
        'Accept':'*/*',
        'Accept-Encoding':'gzip, deflate, br, zstd',
        'Accept-Language':'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Cache-Control':'no-cache',
        'Connection':'keep-alive',
        'Host':'127.0.0.1',
        'Pragma':'no-cache',
        'Referer':'http://127.0.0.1/mgr/',
        'Sec-Fetch-Dest':'script',
        'Sec-Fetch-Mode':'no-cors',
        'Sec-Fetch-Site':'same-origin',
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
        'sec-ch-ua':'"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile':'?0',
        'sec-ch-ua-platform':'"Windows"'
      },
      
    )


    # Request #10
    response = client.get(
      'http://127.0.0.1/cdnjs/jquery/3.5.1/jquery.min.js',
      headers={
        'Accept':'*/*',
        'Accept-Encoding':'gzip, deflate, br, zstd',
        'Accept-Language':'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Cache-Control':'no-cache',
        'Connection':'keep-alive',
        'Host':'127.0.0.1',
        'Pragma':'no-cache',
        'Referer':'http://127.0.0.1/mgr/',
        'Sec-Fetch-Dest':'script',
        'Sec-Fetch-Mode':'no-cors',
        'Sec-Fetch-Site':'same-origin',
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
        'sec-ch-ua':'"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile':'?0',
        'sec-ch-ua-platform':'"Windows"'
      },
      
    )


    # Request #11
    response = client.get(
      'http://127.0.0.1/cdnjs/twitter-bootstrap/3.3.7/js/bootstrap.min.js',
      headers={
        'Accept':'*/*',
        'Accept-Encoding':'gzip, deflate, br, zstd',
        'Accept-Language':'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Cache-Control':'no-cache',
        'Connection':'keep-alive',
        'Host':'127.0.0.1',
        'Pragma':'no-cache',
        'Referer':'http://127.0.0.1/mgr/',
        'Sec-Fetch-Dest':'script',
        'Sec-Fetch-Mode':'no-cors',
        'Sec-Fetch-Site':'same-origin',
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
        'sec-ch-ua':'"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile':'?0',
        'sec-ch-ua-platform':'"Windows"'
      },
      
    )


    # Request #12
    response = client.get(
      'http://127.0.0.1/cdnjs/admin-lte/2.4.8/js/adminlte.min.js',
      headers={
        'Accept':'*/*',
        'Accept-Encoding':'gzip, deflate, br, zstd',
        'Accept-Language':'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Cache-Control':'no-cache',
        'Connection':'keep-alive',
        'Host':'127.0.0.1',
        'Pragma':'no-cache',
        'Referer':'http://127.0.0.1/mgr/',
        'Sec-Fetch-Dest':'script',
        'Sec-Fetch-Mode':'no-cors',
        'Sec-Fetch-Site':'same-origin',
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
        'sec-ch-ua':'"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile':'?0',
        'sec-ch-ua-platform':'"Windows"'
      },
      
    )


    # Request #13
    response = client.get(
      'http://127.0.0.1/mgr/index.js?da2d77692f92dc8bc168',
      headers={
        'Accept':'*/*',
        'Accept-Encoding':'gzip, deflate, br, zstd',
        'Accept-Language':'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Cache-Control':'no-cache',
        'Connection':'keep-alive',
        'Host':'127.0.0.1',
        'Pragma':'no-cache',
        'Referer':'http://127.0.0.1/mgr/',
        'Sec-Fetch-Dest':'script',
        'Sec-Fetch-Mode':'no-cors',
        'Sec-Fetch-Site':'same-origin',
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
        'sec-ch-ua':'"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile':'?0',
        'sec-ch-ua-platform':'"Windows"'
      },
      
    )


    # Request #14
    response = client.get(
      'http://127.0.0.1/api/mgr/customers?action=list_customer&pagenum=1&pagesize=5&keywords=&_=1780402261414',
      headers={
        'Accept':'*/*',
        'Accept-Encoding':'gzip, deflate, br, zstd',
        'Accept-Language':'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Cache-Control':'no-cache',
        'Connection':'keep-alive',
        'Content-Type':'application/x-www-form-urlencoded',
        'Host':'127.0.0.1',
        'Pragma':'no-cache',
        'Referer':'http://127.0.0.1/mgr/',
        'Sec-Fetch-Dest':'empty',
        'Sec-Fetch-Mode':'cors',
        'Sec-Fetch-Site':'same-origin',
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
        'X-Requested-With':'XMLHttpRequest',
        'sec-ch-ua':'"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile':'?0',
        'sec-ch-ua-platform':'"Windows"'
      },
      
    )


    # Request #15
    response = client.get(
      'http://127.0.0.1/cdnjs/admin-lte/2.4.8/img/avatar.png',
      headers={
        'Accept':'image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8',
        'Accept-Encoding':'gzip, deflate, br, zstd',
        'Accept-Language':'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Cache-Control':'no-cache',
        'Connection':'keep-alive',
        'Host':'127.0.0.1',
        'Pragma':'no-cache',
        'Referer':'http://127.0.0.1/mgr/',
        'Sec-Fetch-Dest':'image',
        'Sec-Fetch-Mode':'no-cors',
        'Sec-Fetch-Site':'same-origin',
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
        'sec-ch-ua':'"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile':'?0',
        'sec-ch-ua-platform':'"Windows"'
      },
      
    )


    # Request #16
    response = client.get(
      'http://127.0.0.1/cdnjs/font-awesome/4.7.0/fonts/fontawesome-webfont.woff2?v=4.7.0',
      headers={
        'Accept':'*/*',
        'Accept-Encoding':'gzip, deflate, br, zstd',
        'Accept-Language':'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Cache-Control':'no-cache',
        'Connection':'keep-alive',
        'Host':'127.0.0.1',
        'Origin':'http://127.0.0.1',
        'Pragma':'no-cache',
        'Referer':'http://127.0.0.1/cdnjs/font-awesome/4.7.0/css/font-awesome.css',
        'Sec-Fetch-Dest':'font',
        'Sec-Fetch-Mode':'cors',
        'Sec-Fetch-Site':'same-origin',
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
        'sec-ch-ua':'"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile':'?0',
        'sec-ch-ua-platform':'"Windows"'
      },
      
    )


    # Request #17
    response = client.get(
      'http://127.0.0.1/cdnjs/twitter-bootstrap/3.3.7/fonts/glyphicons-halflings-regular.woff2',
      headers={
        'Accept':'*/*',
        'Accept-Encoding':'gzip, deflate, br, zstd',
        'Accept-Language':'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Cache-Control':'no-cache',
        'Connection':'keep-alive',
        'Host':'127.0.0.1',
        'Origin':'http://127.0.0.1',
        'Pragma':'no-cache',
        'Referer':'http://127.0.0.1/cdnjs/twitter-bootstrap/3.3.7/css/bootstrap.min.css',
        'Sec-Fetch-Dest':'font',
        'Sec-Fetch-Mode':'cors',
        'Sec-Fetch-Site':'same-origin',
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
        'sec-ch-ua':'"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile':'?0',
        'sec-ch-ua-platform':'"Windows"'
      },
      
    )


    # Request #18
    response = client.get(
      'http://127.0.0.1/hybridaction/zybTrackerStatisticsAction?data=%7B%7D&__callback__=__cb__zybTrackerStatisticsAction__40e56ca8_dd8e_4aba_b583_249134ce676a__0',
      headers={
        'Accept':'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'Accept-Encoding':'gzip, deflate, br, zstd',
        'Accept-Language':'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Cache-Control':'no-cache',
        'Connection':'keep-alive',
        'Host':'127.0.0.1',
        'Pragma':'no-cache',
        'Referer':'http://127.0.0.1/mgr/',
        'Sec-Fetch-Dest':'iframe',
        'Sec-Fetch-Mode':'navigate',
        'Sec-Fetch-Site':'same-origin',
        'Upgrade-Insecure-Requests':'1',
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
        'sec-ch-ua':'"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile':'?0',
        'sec-ch-ua-platform':'"Windows"'
      },
      
    )


    # Request #21
    response = client.get(
      'http://127.0.0.1/hybridaction/zybTrackerStatisticsAction?data=%7B%7D&__callback__=__cb__zybTrackerStatisticsAction__39e3b3c7_6b9d_4a7d_b382_189b4e5b27a1__1',
      headers={
        'Accept':'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'Accept-Encoding':'gzip, deflate, br, zstd',
        'Accept-Language':'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Cache-Control':'no-cache',
        'Connection':'keep-alive',
        'Host':'127.0.0.1',
        'Pragma':'no-cache',
        'Referer':'http://127.0.0.1/mgr/',
        'Sec-Fetch-Dest':'iframe',
        'Sec-Fetch-Mode':'navigate',
        'Sec-Fetch-Site':'same-origin',
        'Upgrade-Insecure-Requests':'1',
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0',
        'sec-ch-ua':'"Chromium";v="148", "Microsoft Edge";v="148", "Not/A)Brand";v="99"',
        'sec-ch-ua-mobile':'?0',
        'sec-ch-ua-platform':'"Windows"'
      },
      
    )



# User behavior function
def behavior1(username): 
    client = HttpClient()
    open_web(client)                # 打开登录页（无需用户名）
    web_one(client, username)       # 登录 + 首页加载
    
    sleep(2)                        # 用 sleep() 而非 time.sleep()
    
    # 列出药品 - 使用合理分页
    params_list_medicine = {
            'action':'list_medicine',
            'pagesize' : 5,
            'pagenum' : 1
        }

    response = client.send(
            'GET',
            'http://127.0.0.1/api/mgr/medicines',
            params=params_list_medicine,
            debug=True
        )
    
    # 可选：校验登录和列表请求是否成功
    # if response.status_code != 200:
    #     print(f"请求失败: {username}, status={response.status_code}")

# emulate 10 user's behavior of the same type
for i in range(10): 
    # 使用服务器上真实存在的账号
    username='byhy'
    # run user behavior function in hyload task (a greenlet)
    run_task(behavior1, username)
    sleep(1) 

# wait for all hyload tasks to end
wait_for_tasks_done()





