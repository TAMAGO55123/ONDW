import subprocess
from discord import Webhook
import aiohttp
import asyncio
import re
import argparse
from os import getenv
from dotenv import load_dotenv
load_dotenv()

async def foo():
    async with aiohttp.ClientSession() as session:
        parser = argparse.ArgumentParser(description="説明")

        parser.add_argument('port',help="ポート")
        parser.add_argument('name',help="サーバーの名前(Webhookの名前)")
        parser.add_argument('payload',help="tcp or udp")

        args = parser.parse_args()
        
        if type(args.port) != str:
            port = str(args.port)
        else:
            port = args.port
        webhook = Webhook.from_url(getenv(f"DISCORD_{args.name}"), session=session)
        #process = subprocess.Popen([getenv("OWNSERVER_PATH"),"--payload",args.payload,"--local-port",port], stdout=subprocess.PIPE, universal_newlines=True)
        process = subprocess.Popen([getenv("OWNSERVER_PATH"),"--endpoint",f"{port}/{args.payload}"], stdout=subprocess.PIPE, universal_newlines=True)

        for line in process.stdout:
            print(line, end="")
            seiki = re.search(r'shard-\d{4}.ownserver.kumassy.com:\d{1,5}', line)
            if seiki:
                if (seiki.group())[-4:] != "5000":
                    await webhook.send(content=seiki.group(),username=args.name)
if __name__ == "__main__":
    asyncio.run(foo())