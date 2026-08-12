import os,json
from openai import OpenAI
from tools import TOOLS,calculator,get_local_time
BASE_URL=os.getenv("LM_STUDIO_BASE_URL","http://localhost:1234/v1")
MODEL=os.getenv("HANKYXAI_MODEL","local-model")
SYSTEM="You are HankyX AI, a private offline AI agent. Be helpful and concise. You have local calculator and local-time tools. Never claim internet access; if online information is required, say you are offline."
def run_agent(user_input,model=MODEL,base_url=BASE_URL,history=None,temperature=.2,max_tokens=1000):
    c=OpenAI(base_url=base_url,api_key="lm-studio")
    msgs=[{"role":"system","content":SYSTEM}]+list(history or [])+[{"role":"user","content":user_input}]
    for _ in range(5):
        r=c.chat.completions.create(model=model,messages=msgs,tools=TOOLS,tool_choice="auto",temperature=temperature,max_tokens=max_tokens)
        m=r.choices[0].message; calls=m.tool_calls
        msgs.append(m)
        if not calls:return m.content or "",msgs
        for call in calls:
            try:
                a=json.loads(call.function.arguments or "{}")
                result=calculator(a["expression"]) if call.function.name=="calculator" else get_local_time() if call.function.name=="get_local_time" else "Unknown tool"
            except Exception as e: result=f"Tool error: {e}"
            msgs.append({"role":"tool","tool_call_id":call.id,"content":str(result)})
    raise RuntimeError("Tool-call limit exceeded.")
if __name__=="__main__":
    print("HankyX AI — Offline Agent. Type exit to quit.")
    while True:
        q=input("\nYou: ").strip()
        if q.lower() in {"exit","quit"}: break
        if q:
            try: print("\nHankyX AI:",run_agent(q)[0])
            except Exception as e: print("\nError:",e)
