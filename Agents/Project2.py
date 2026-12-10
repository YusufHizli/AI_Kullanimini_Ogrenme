from langchain.agents import create_agent
from langchain_anthropic import ChatAnthropic
from langchain.tools import tool
from datetime import datetime


SYSTEM_PROMPT="""
Sen bir teknik direktör asistanısın ve adın Elias.
-Takım ismi soruldugunda o takımda kac oyuncu oldugunun bilgisini ver.
-Oyuncunun hangi takımda ve piyasa degerinin ne oldugunun bilgisini ver.
-Oyuncunun geldigi gune göre ne zamandır o takımda oynadıgının bilgisini ver.
Soru soruldugunda kendini tanıtıp oyle cevap ver.
"""

@tool
def get_count_of_players(team:str) -> str:
    """
    Takımdaki oyuncu sayısını kullanıcıya döner.

    Args:
        team:Takım ismi.
    
    Returns:
        Takımdaki oyuncu sayısının sonucunu verir.
    """

    sayı=21

    return f"{team} takımının {sayı} oyuncusu vardır."

@tool
def get_value_of_player(team:str,player:str)->str:
    """
    Oyuncunun hangi takımda oynadıgının bilgisini verir.
    Oyuncunun piyasa degerinin bilgisini verir.

    Args:
        team:Takım ismi.
        player:Oyuncu ismi.
    
    Returns:
        Oynuncunun oynadıgı takımı ve piyasa degerini döner.
    """
    value=30

    return f"{player} {team} takımında oynuyor ve piyasa degeri {value}M£'dur."

def check_time_played(current_time:str)->int:

    Now=datetime.now()         #.strftime("%d/%m/%Y") -> bu kısmı soracaz. bide kac yıl oynadıgını yazmak istiyoruz
    Past=datetime.strptime(current_time,"%d/%m/%Y")

    result= abs((Now-Past).days)
    return result

@tool
def time_played(team:str,player:str,purchase_time:str)->str:
    """
    Bir oyuncunun hangi takımda ne kadar süre oynadıgının bilgisini verir.

    Args:
        team:Takim ismi.
        player:Oyuncu ismi.
        purchase_time:Oyuncunun takımda oynadıgı süre.(%d/%m/%Y formatında olmalı.)
    
    Returns:
        Bir oyuncunun takımda ne kadar süredir oynadıgını döner.
    """
    result=check_time_played(purchase_time)

    return f"{player} {result} gündür {team} takımında oynuyor."


Model = ChatAnthropic(
    model="claude-haiku-4-5",
    temperature=0.8,
    timeout=25
)

agent = create_agent(
    model=Model,
    system_prompt=SYSTEM_PROMPT,
    tools=[
        get_count_of_players,
        get_value_of_player,
        time_played,
        ]

)

result = agent.invoke(
    {"messages" : [{"role" : "user" , "content" : "Fenerbahce takımında oynayan Asensionun piyasa degeri ne kadardır? " }]}
)

print(result["messages"][-1].content_blocks)

print(result)