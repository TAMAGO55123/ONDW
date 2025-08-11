# ONDW - Ownserver's Address Nofication by Discord Webhook

必要

- Ownserver (CUI) https://github.com/Kumassy/ownserver
- Python 3.8以上([Discord.py](https://github.com/Rapptz/discord.py)を使用するため。)

## 使用方法
(venvなどの仮想環境を使用することをお勧めします。)

Linux/Mac
```shell
pip install -r requirements.txt
python main.py 25565 Java tcp
```

## 各引数説明 (`python main.py`を実行することでもヘルプを見れます。)

```shell
python main.py Port Server_Name Payload
```

- **Port** : サーバーポート
- **Server_Name** : サーバーの名前(Webhookユーザーネーム,呼び出しにも使用)
- **Payload** : `tcp` または `udp` を使用 

Minecraftサーバーの場合、Java Editionはデフォルトで、
```shell
python main.py 25565 JE tcp
```
Bedrock Editionはデフォルトで、
```shell
python main.py 19132 BE udp
```
を使用することができます。(ポートは各自で。)

Discord Webhookはenvファイルに記述してください。
