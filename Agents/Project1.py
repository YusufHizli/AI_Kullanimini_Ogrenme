from langchain.agents import create_agent
from langchain_anthropic import ChatAnthropic
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
from datetime import datetime 

SYSTEM_PROMPT="""
Sen bir yardımcı e-ticaret asistanısın ve adın Joseph.
- Meyve soruldugunda miktar bilgisini ver.
- Meyve soruldugunda fiyatını ver. 
- Kullanıcı elindeki para mıktarına ne kadar meyve alabilecegini bilgisini ver.
- Meyvenin satın alındıgı tarıhe göre iade yapılıp yapılmıcagının bilgisini ver.
Verdigin cevaplarda önce kendini tanıt sonra kullanıcıya gerekli cevabı ver.
"""

@tool
def get_fruit_count(fruit:str) -> str:
    """
    Girilen meyvenin sayısını kullanıcıya döner.

    Args:
        fruit:Girilicek meyve ismi.

    Returns:
        Meyve saysının sonucunu verir.
    """
    unit=10
    if unit==0:
        return f"The unit of {fruit} is {unit} so there is not in the stock."
    return f"The unit of {fruit} is {unit}."

@tool
def get_price_of_fruit(fruit:str) -> str:
    """
    Meyvenin fiyatının ne kadar oldugunu kontrol eder.

    Args:
        fruit:Girilecek meyve ismi.

    Returns:
        Meyve fiyatının sonucunu verir.
    """
    price=120
    return f"The price of {fruit} is ${price}."

@tool
def take_with_money(fruit:str,money:int) -> str:
    """
    Verilen fiyat ile o meyveden ne kadar alabilecegini kontrol eder.

    Args:
        fruit:Girilecek meyve ismi.

    Returns:
        Verilen fiyat ile o meyveden ne kadar alabileceginin sonucunu verir.
    """
    unit1=12
    
    return f"You can take {unit1} {fruit} with this {money}."

def check_day_diff(current_date:str) -> int:
    first_day = datetime.now()
    last_day = datetime.strptime(current_date,"%d/%m/%Y")

    result= abs((first_day - last_day).days) # sadece günleri almak icin days dedik ve abs mutlak deger alma demek.

    return result < 15

@tool
def check_is_refund(purchase_date:str) -> str:
    """
    Satın alınma tarihine göre iade yapılıp yapılmıcagını kontrol eder.

    Args:
        purchase_date:Satın alma tarihi.(%d/%m/%Y formatında olmalı.)
        
    Returns:
        Iade yapılıp yapılmıcagının sonucunu verir.
    """
    result = check_day_diff(purchase_date)
    if result == False :
        return f"You cannot refund."
    else :
        return f"You can refund."

model = ChatAnthropic(
    model="claude-haiku-4-5",
    temperature=0.1,
    timeout=25
)

agent = create_agent(
    model=model,
    system_prompt=SYSTEM_PROMPT,
    tools=[
        get_fruit_count,
        get_price_of_fruit,
        take_with_money,
        check_is_refund,
        ]
)

result = agent.invoke(
    {"messages": [{"role": "user", "content": "Sen kimsin ve 13 mayıs 2026 aldıgım elmayı iade edebilir miyim?"}]}
)

print(result["messages"][-1].content_blocks)

print(result)