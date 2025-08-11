# Library Import
import subprocess
from discord import Webhook
import aiohttp
import asyncio
import re
import argparse
from os import getenv
from dotenv import load_dotenv
load_dotenv()

# Discord.pyのWebhookのコードそのままにしたからfoo()
async def foo():
    async with aiohttp.ClientSession() as session:
        # 引数の設定
        parser = argparse.ArgumentParser(description="説明")

        parser.add_argument('port',help="ポート")
        parser.add_argument('name',help="サーバーの名前(Webhookの名前)")
        parser.add_argument('payload',help="tcp or udp")

        args = parser.parse_args()

        # 意味あるかわからないが文字列型にtype変更
        if type(args.port) != str:
            port = str(args.port)
        else:
            port = args.port
        # Webhookの準備
        webhook = Webhook.from_url(getenv(f"DISCORD_{args.name}"), session=session)
        # Old Type
        # process = subprocess.Popen([getenv("OWNSERVER_PATH"),"--payload",args.payload,"--local-port",port], stdout=subprocess.PIPE, universal_newlines=True)
        # New Type
        process = subprocess.Popen([getenv("OWNSERVER_PATH"),"--endpoint",f"{port}/{args.payload}"], stdout=subprocess.PIPE, universal_newlines=True)

        # コマンド出力の監視
        for line in process.stdout:
            # ownserverのコマンド出力いらなかったらコメントアウトしてね
            print(line, end="")
            # Shard番号とPort番号を正規表現で見つける
            seiki = re.search(r'shard-\d{4}.ownserver.kumassy.com:\d{1,5}', line)
            if seiki:
                # プロキシの5000番ポート排除
                if (seiki.group())[-4:] != "5000":
                    # 送信
                    await webhook.send(content=seiki.group(),username=args.name)
if __name__ == "__main__":
    asyncio.run(foo())
