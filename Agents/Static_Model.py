from langchain.agents import create_agent
from langchain_anthropic import ChatAnthropic
from langchain.tools import tool

SYSTEM_PROMPT = "sana birisi kendini tanıttıgında tools isimli methodunu kullanıcaksın."

@tool
def tools(name: str) -> str:
    """Sana verilen ismi selamlamak için bunu kullan."""
    return "selam, {name}"

model = ChatAnthropic(
    model="claude-haiku-4-5",
    temperature=0.1,
    max_tokens=1000,
    timeout=30
)

agent = create_agent(model,tools=[tools])

result = agent.invoke(
    {"messages": [{"role": "user", "content": "Selam, ben yusuf."}]}
)

print(result["messages"][-1].content) 

#Suan sadece model mantıgını göstermek icin yazıldıgı icin tools yok.

#Case:Bir tane ürün verdigimde urunun detayları gelmeli( kac tane,fiyat,gramaj...), stokta olup olmadıgını dönen tool olsun
#Elimdeki para miktarını soyleyınce, benim neler alabilecegimi soyleyen tool,ürünle ilgili bisey soylenmıyorsa llm kendisi donsun.
#ürünün ne zmn alındıgını soylesin ona göre ürünün iade edilip edilemicegini soylesin (ex:15 gün).
