import json,subprocess,sys
def ke(kws,src='gkp'):
  out={}
  for i in range(0,len(kws),100):
    cmd=['curl','-sS','-m','60','-H','Authorization: Bearer proxy-injected','-H','Accept: application/json','-X','POST','https://api.keywordseverywhere.com/v1/get_keyword_data',
         '--data-urlencode',f'dataSource={src}','--data-urlencode','country=us','--data-urlencode','currency=usd']
    for k in kws[i:i+100]: cmd+=['--data-urlencode',f'kw[]={k}']
    r=json.loads(subprocess.run(cmd,capture_output=True,text=True).stdout)
    if 'data' not in r: print(r); sys.exit(1)
    for d in r['data']: out[d['keyword']]=(d['vol'],d['cpc']['value'],d['competition'])
    print('credits left',r.get('credits'),'used',r.get('credits_consumed'),file=sys.stderr)
  return out
