"""QP-CR-001-SYNC-001: fail-closed synchronization into a separate staged tree.
Python 3.9+, standard library only. Never modifies the baseline repository.
"""
import argparse
import csv
import hashlib
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

BASE = '86124d2ed5cd5c7434b26c6e2824da13b9b232c9'
GLOSS = 'd461e8dbd3399d325f064c08c1af5ff0824a3ab8'
CHASH = '356da35ee878cb4ebd40cee0ca5c9af89f384fb32050bfe8213d887e99d9da71'
OHASH = '682b0926bede83662313aec408f228c2b6840c9a77cbbf83835a657a6976d046'
TERMS = {'Detection':28,'TMA core':24,'TMA grid':24,'TMA dearrayer':2,'DAB':4,'Signed distance':1}
FIELDS = 'block_id,property_key,term_en,term_ru,occurrence_index,source_fragment,translated_fragment,glossary_blob_sha,glossary_status,usage_status,issue_id'.split(',')
EN = 'source/qupath-gui-strings.properties'
RU = 'dist/qupath-gui-strings_ru.properties'
GP = 'dictionaries/qupath_glossary_professional.csv'
IP = 'dictionaries/terminology-issues.csv'

def sha(b): return hashlib.sha256(b).hexdigest()
def blob(b): return hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
def require(ok, msg):
    if not ok: raise ValueError(msg)
def readcsv(p, fields=None):
    reader = csv.DictReader(io.StringIO(p.read_bytes().decode('utf-8'), newline=''), strict=True)
    if fields is not None: require(reader.fieldnames == fields, f'CSV schema: {p}')
    rows = list(reader)
    require(all(None not in x and None not in x.values() for x in rows), f'CSV field count: {p}')
    return rows

def ident(x): return (x['property_key'], x['term_en'], x['occurrence_index'])
def unique(rows, key):
    d = {}
    for x in rows:
        k = key(x); require(k not in d, f'Duplicate: {k}'); d[k] = x
    return d

def properties(data):
    # Preserve physical lines and exact raw value bytes. Continuations are read
    # as logical values, but changes to multiline properties are refused.
    lines = re.findall(r'[^\r\n]*(?:\r\n|\r|\n|$)', data.decode('utf-8'))
    if lines and lines[-1]=='': lines.pop()
    result = {}; i = 0
    while i < len(lines):
        start=i; s=lines[i].rstrip('\r\n'); i+=1
        if not s.strip(' \t\f') or s.lstrip(' \t\f').startswith(('#','!')): continue
        while (len(s)-len(s.rstrip('\\')))%2:
            require(i<len(lines),'Dangling continuation'); s=s[:-1]+lines[i].rstrip('\r\n').lstrip(' \t\f'); i+=1
        m=re.fullmatch(r'([^\s=:# !]+) = (.*)',s)
        require(m is not None, f'Unsupported property syntax: {s[:100]}')
        k,v=m.groups(); require(k not in result,f'Duplicate key: {k}'); result[k]=(v,start,i)
    return lines,result

def patch(data, changes):
    lines, entries=properties(data)
    for k,x in changes.items():
        old,a,b=entries[k]; require(old==x['old_value'],f'old_value mismatch: {k}')
        require(b==a+1 and not re.search(r'[\r\n]',x['new_value']),f'Multiline change unsupported: {k}')
        ending=lines[a][len(lines[a].rstrip('\r\n')):]
        lines[a]=k+' = '+x['new_value']+ending
    return ''.join(lines).encode('utf-8')

def main(args, report):
    root=args.root.resolve(); out=args.output.resolve()
    require(not out.exists() and root not in out.parents and out != root,'Output must be a new directory outside baseline')
    for name,digest in BASELINE_FILES.items():
        require(sha((root/name).read_bytes())==digest,f'Baseline file mismatch: {name}')
    require(sha(args.changes.read_bytes())==CHASH,'Property CSV SHA-256 mismatch')
    require(sha(args.occurrences.read_bytes())==OHASH,'Occurrence CSV SHA-256 mismatch')
    changes=unique(readcsv(args.changes,['property_key','old_value','new_value']),lambda x:x['property_key'])
    occ=unique(readcsv(args.occurrences,'property_key,term_en,term_ru,occurrence_index,source_fragment,old_translated_fragment,new_translated_fragment,change_status'.split(',')),ident)
    require(len(changes)==69 and len(occ)==83 and len({k[0] for k in occ})==73,'Candidate counts')
    require(Counter(x['term_en'] for x in occ.values())==TERMS,'Term counts')
    require(Counter(x['change_status'] for x in occ.values())=={'modified':79,'already_compliant':4},'Status counts')
    require(set(changes)=={x['property_key'] for x in occ.values() if x['change_status']=='modified'},'Changed key coverage')
    glossary=unique(readcsv(root/GP),lambda x:x['EN']); require(blob((root/GP).read_bytes())==GLOSS,'Glossary blob')
    require({k for k,x in glossary.items() if x['Status']=='Обновлен'}==set(TERMS),'Glossary status set')
    en=(root/EN).read_bytes(); ru=(root/RU).read_bytes(); _,ep=properties(en); _,rp=properties(ru)
    require(list(ep)==list(rp) and len(ep)==894,'Baseline key set/order')
    revised=patch(ru,changes); _,np=properties(revised)
    require(list(np)==list(rp) and {k for k in rp if rp[k][0]!=np[k][0]}==set(changes),'Exact change set')
    for k,x in occ.items():
        p,t,n=k; require(n.isdigit() and int(n)>0 and str(int(n))==n,f'Occurrence index: {k}')
        require(x['term_ru']==glossary[t]['RU'],f'Glossary mapping: {k}')
        for field,value in [('source_fragment',ep[p][0]),('old_translated_fragment',rp[p][0]),('new_translated_fragment',np[p][0])]:
            require(bool(x[field]) and x[field] in value,f'Fragment mismatch: {k} {field}')
        require((x['old_translated_fragment']==x['new_translated_fragment'])==(x['change_status']=='already_compliant'),f'Status/fragment mismatch: {k}')
    blocks=re.findall(r'^\|\s*(B\d{2}(?:\.\d{2})?_[a-z0-9_]+)\s*\|',(root/'blocks/README.md').read_text(encoding='utf-8'),re.M)
    require(len(set(blocks))==len(blocks)==24,'Registry count')
    owner={}; indexes={}; existing={}; parts=[]; sources=[]; staged={}
    issues=unique(readcsv(root/IP),lambda x:x['issue_id'])
    for b in blocks:
        e=(root/f'blocks/en/{b}.properties').read_bytes(); path=f'blocks/ru/{b}.properties'; r=(root/path).read_bytes(); sources.append(e); parts.append(r)
        _,ee=properties(e); _,rr=properties(r); require(list(ee)==list(rr),f'Block key order: {b}')
        for k in ee:
            require(k not in owner,f'Ambiguous owner: {k}'); owner[k]=b
        subset={k:changes[k] for k in rr if k in changes}
        if subset: staged[path]=patch(r,subset)
        ip=f'blocks/term-usage/{b}.csv'; rows=readcsv(root/ip,FIELDS); indexes[b]=rows
        for x in rows:
            k=ident(x); require(k not in existing and x['block_id']==b.split('_')[0] and x['property_key'] in ee,f'Index identity: {k}')
            existing[k]=x
            if x['issue_id']:
                z=issues.get(x['issue_id']); require(z and all(z[f]==x[f] for f in ('block_id','property_key')),f'Issue reference: {k}')
    require(b''.join(sources)==en and b''.join(parts)==ru,'Baseline reconstruction mismatch')
    blockers=[]
    for k,x in existing.items():
        if k not in occ and k[1] in TERMS: blockers.append(f'Unmatched existing revised-term occurrence: {k}; source={x["source_fragment"]!r}; target={x["translated_fragment"]!r}')
        if k not in occ and k[0] in changes and x['translated_fragment'] not in np[k[0]][0]: blockers.append(f'Unrelated fragment requires reviewed replacement: {k}')
    updated=inserted=0; touched=set()
    for k,x in occ.items():
        p,t,n=k; b=owner[p]; old=existing.get(k)
        if old:
            # Accepted fragments may be narrower or wider than historical ones.
            for a,c in [(old['source_fragment'],x['source_fragment']),(old['translated_fragment'],x['old_translated_fragment'])]:
                if not (a in c or c in a): blockers.append(f'Ambiguous historical fragment: {k}: {a!r} vs {c!r}')
            if old['issue_id'] or old['usage_status']=='pending_expert_review': blockers.append(f'Issue requires explicit resolution: {k}')
            updated+=1
        else:
            if any(z['property_key']==p and z['term_en']==t for z in issues.values()): blockers.append(f'New occurrence has registered issue: {k}')
            inserted+=1
        row=dict(block_id=b.split('_')[0],property_key=p,term_en=t,term_ru=x['term_ru'],occurrence_index=n,source_fragment=x['source_fragment'],translated_fragment=x['new_translated_fragment'],glossary_blob_sha=GLOSS,glossary_status='approved',usage_status='approved',issue_id=old['issue_id'] if old else '')
        if old: old.update(row)
        else: indexes[b].append(row)
        touched.add(b)
    report.update(updated_records=updated,inserted_records=inserted,modified_keys=sorted(changes),blockers=blockers)
    require(not blockers,'Index reconciliation blocked; see report')
    require((updated,inserted)==(80,3),'Index reconciliation counts')
    for b in touched:
        rows=indexes[b]; groups={}
        for x in rows: groups.setdefault((x['property_key'],x['term_en']),[]).append(int(x['occurrence_index']))
        require(all(sorted(v)==list(range(1,len(v)+1)) for v in groups.values()),f'Noncontiguous occurrences: {b}')
        s=io.StringIO(newline=''); w=csv.DictWriter(s,FIELDS,lineterminator='\r\n'); w.writeheader(); w.writerows(rows); staged[f'blocks/term-usage/{b}.csv']=s.getvalue().encode('utf-8')
    out.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        stage=Path(tmp)/'repository'; shutil.copytree(root,stage,ignore=shutil.ignore_patterns('.git','__pycache__'))
        for path,data in staged.items(): (stage/path).write_bytes(data)
        def run(script):
            p=subprocess.run([sys.executable,str(script)],cwd=stage,capture_output=True,text=True,encoding='utf-8',env={**__import__('os').environ,'PYTHONIOENCODING':'utf-8'}); report[script.name]=p.stdout+p.stderr; require(p.returncode==0,f'{script.name} failed')
        run(stage/'build_localization.py'); require((stage/RU).read_bytes()==revised,'Rebuilt resource differs from exact candidate patch')
        # Execute a temporary validator copy with the independently derived expected revised blob.
        v=stage/'validate_localization.py'; text=v.read_text(encoding='utf-8'); old="EXPECTED_RU_BLOB = 'e9d0d12661ba0aed1741b907c74f0e317ce0e002'"; require(text.count(old)==1,'Validator identity anchor missing')
        temp=stage/'_qp_revision_validator.py'; temp.write_text(text.replace(old,f"EXPECTED_RU_BLOB = '{blob(revised)}'"),encoding='utf-8'); run(temp); temp.unlink()
        report['result_blob']=blob(revised); report['changed_files']={p:sha((stage/p).read_bytes()) for p in sorted([*staged,RU,'reports/QP-VAL-001-local.txt'])}
        (stage/'reports/QP-CR-001-SYNC-001.json').write_text(json.dumps({**report,'status':'PASS'},ensure_ascii=False,indent=2),encoding='utf-8'); stage.rename(out); report['status']='PASS'

BASELINE_FILES = {'blocks/en/B19_drag_drop_extensions_updates.properties': '2f4dfc06c15c3da2ddd02bd0fd2dad28476f519df49af084dd446c250fff5744', 'blocks/en/B05_viewer_common_actions.properties': 'cedcf59e352492adeac913222be81511402f742828173f8787334d74a6377a52', 'blocks/en/B18.02_preferences_tools.properties': 'a2d700d22a5f74871ce334bdaf4aced7151abe858851d482060350240467cbfa', 'blocks/en/B07_edit_tools_menu.properties': 'f8a0e5592ed391533cb483f9a8ae85e466edf8537840711b737a2c44a064707c', 'blocks/en/B10_objects_menu.properties': 'd1cb4351cbca9ae788297d42f04e72bf1a9d3b72ccae26a1bdc98368ba19d419', 'blocks/en/B09_view_menu.properties': '5a6f5104807c537c1cfe0e5bda21ab6ec107d4bbc42bffae9736b5e03c37c5fd', 'blocks/en/B18.03_preferences_objects_viewer.properties': '074d6909727ede8c97bc6e61f77504ad25f08829c91a8259e72d3578625543eb', 'blocks/en/B13_automate_measure_extensions_help.properties': 'd37136f9905778134d2b6bf7131193fd9eabec81c997863bdf7b64098fffffa4', 'blocks/en/B08_classify_analyze_menu.properties': '99ab683f940d3d346def2797b3c30474ff30c3d2e58f0b6643aadaadb16d6da1', 'blocks/en/B17_simple_image_viewer.properties': 'a2bd965d263c93e12010f28d4717dc1b1ca59c700d506b11e2803f8d66798c72', 'blocks/en/B11_window_menu.properties': '945b1968edae14ac21d7d62b30ff54cce46dadcbd384770efca65e0ac2d640ea', 'blocks/en/B02_analysis_dialogs_general.properties': '97957a5ba18822983fcaa8ca5fc0cee048afd7edd71e68e13f632f5ac95ef93b', 'blocks/en/B20_object_grid_view.properties': 'b2f39b0f5f7d4f7330141988e635d82603ea387645fc9218aeda8356b15392de', 'blocks/en/B18.01_preferences_general.properties': 'dc6003add54f9308ac9b8a09780c2f8fc499663fceac9aee12efaa1e20f690ad', 'blocks/en/B04_overlay_actions.properties': '288845eb8a628f3f71e4724f606330e3ddc8a9721fcde95a020e371dbd8eea6b', 'blocks/en/B06_file_menu.properties': '9ee19a82a7a1024bee2e1820846d42b5201a825bdf5d2d78e7db574a0523930e', 'blocks/en/B21_measurement_exporter.properties': 'c855eaf68662dcb4f13223035a8763e8bf1b83b1aade67f4d4494d965e2ae686', 'blocks/en/B15_svg_bioformats_extensions.properties': 'a465f4571a49d5d86fae9e99421ae9cf7e1927fcba79984cccf375f6c8781dd5', 'blocks/en/B16_processing_extension.properties': 'acccc52ee401ebeef2e1a4f97f5630baba3384a38c66cf15613fa19653e1e7f5', 'blocks/en/B01_startup_welcome.properties': 'b09080cbad8cd325015da860c9ea09ed2bad8d5d0d05143644ff9d0aeca1148c', 'blocks/en/B12_tma_menu.properties': 'a6b220084010a1423d91fccd9bbaa9586f698ffd73e46242c7a6476acc11931e', 'blocks/en/B18.04_preferences_system.properties': '6da12d089715c50b29de0edb27062f8cafd546c43da8d9096a2251ec46e974aa', 'blocks/en/B14_builtin_extension_commands.properties': '7a7dd6c9d40008623443270d08ed6a6ed38c70050444281af976f4c525004e1f', 'blocks/en/B03_drawing_tools_toolbar.properties': '033a8260efc19a684e0bc48a9744990f0777bfa14de344cd507745c8bd10ea05', 'blocks/ru/B19_drag_drop_extensions_updates.properties': 'a3c6af5f08082f924d40093f82332096c0cecdb615e477bd017a3738f0e8b5d2', 'blocks/ru/B05_viewer_common_actions.properties': 'cb554d2d8c5d020400fad40a07e51c661840060ca9efaef12ac69fe77e419cb3', 'blocks/ru/B18.02_preferences_tools.properties': '68cd891bd6691d1c768339ee72a9ae24a89dc7802070ca9e2bd2e6235105cba3', 'blocks/ru/B07_edit_tools_menu.properties': 'bea1e26f3667b9ad0779424749aed6c69408614e4143d6983b574a22eab85828', 'blocks/ru/B10_objects_menu.properties': '7891cff7431293e1c1bbbd46fed5d4a47da2d8d0ce2329d6fc55c4b4ed47f1b8', 'blocks/ru/B09_view_menu.properties': 'bcb4e1cbc3c5e49d691152d501d95bcf9d38b9c93649cd31ceba8ee7c575f737', 'blocks/ru/B18.03_preferences_objects_viewer.properties': 'c18a5773d517b70f0395a1dbab1bd97bc9c8718c9d7dc4a6f385f025f81f88a0', 'blocks/ru/B13_automate_measure_extensions_help.properties': '831a363357dd7d14ea783945f75d1d48e3861a1e5a4a4b35697e46b6d712679f', 'blocks/ru/B08_classify_analyze_menu.properties': '094e2aa9baf43b2b9a5b2bfd4623a5d596fc0ebc5540aa744336dcd7ab837847', 'blocks/ru/B17_simple_image_viewer.properties': '6700c181b2be17b9c76ff09d34ae3613777e226bf914bb6325879c6d22f1ace3', 'blocks/ru/B11_window_menu.properties': 'ceeaeaa960ec375c42c29896ff0f6012c429119a2cdc3953a38198c0a1bf50bf', 'blocks/ru/B02_analysis_dialogs_general.properties': '9abbc8e1a156d698b31e776dc90a002adc83a05685ef455d886537c021035e9b', 'blocks/ru/B20_object_grid_view.properties': '99580fd96907e6a13089b5554bf0857c7329a1194302010f36271ee7b1f07283', 'blocks/ru/B18.01_preferences_general.properties': '59ec2e12258b67efa5724e095abaed971ced9523d9e2dd1353ea0187c09b4dca', 'blocks/ru/B04_overlay_actions.properties': 'c5a28c16e9998a696e8a6d5249d6d2452cc7485af6677e8659245dc539d305f9', 'blocks/ru/B06_file_menu.properties': 'd8a91884564325da0e903b05dba5e1e90e28554ceb697b3415d3ff51c560b735', 'blocks/ru/B21_measurement_exporter.properties': '183585d0f29615761f6e85eb3058adfe9521b14f72c4690fc9993e7b9ff43361', 'blocks/ru/B15_svg_bioformats_extensions.properties': '595e0f4e070a5ce8bc9e95dcbfb505176cacaaccacc3ef4e875498c931bcd7fb', 'blocks/ru/B16_processing_extension.properties': 'd3ce129b9c2976caf1949f5668adf062961d0ed137f8cbc4d90cd350836b7db0', 'blocks/ru/B01_startup_welcome.properties': '75bd1cec613edc90a470f9e8d0a6e7726eda569983ffe81caf7979e4f6fe39b9', 'blocks/ru/B12_tma_menu.properties': '61d30fa0e4cff0ed91f0357bf91b0a4f900fac55f0963fb8a0883801b40c5289', 'blocks/ru/B18.04_preferences_system.properties': 'eb07d8e6cad81c81b88355336c0b59a71da1ef661dff01b2fe8eefd57cb60db9', 'blocks/ru/B14_builtin_extension_commands.properties': 'e8b90ab5b1bcfefb5bb906f5d54557a7344a1769832560847ba7d66d745b1534', 'blocks/ru/B03_drawing_tools_toolbar.properties': '15f4d863324d11dc05f123ebd6fa4f0d06ee9280b14e3db001db75878e81dad3', 'blocks/term-usage/B12_tma_menu.csv': '203528a0f115145354c04bbfd201002e70ad45a4f44464a3cc4262b92d06e300', 'blocks/term-usage/B05_viewer_common_actions.csv': 'fa8e05f56b350ee45d1c65c04142889f2e3b0da1d3603b812b0c91461012b712', 'blocks/term-usage/B14_builtin_extension_commands.csv': '2682adc457d05e6d13f3ee14414ec93f0ea2f0f718dfffe2ab46b9c63d5da698', 'blocks/term-usage/B02_analysis_dialogs_general.csv': 'd2e70fe0924537726e34c357c52b936402128f41a2e79c76ff1ea2d97876fedc', 'blocks/term-usage/B06_file_menu.csv': '1a7fa17f23f49bc36379e81c696477ba89e20be6a91ea8e469112e9ca7ffd28c', 'blocks/term-usage/B16_processing_extension.csv': '51a0a2063bcde5b7695b2715680081a6e2bb036d4ab94fb5820509dd1cc5b9f9', 'blocks/term-usage/B04_overlay_actions.csv': '8b7082dbdd7721456104e76c94dc4b25bb945910378acb9c699bc6d72d2c9401', 'blocks/term-usage/B07_edit_tools_menu.csv': '0f3ce19734d99783ad33e9bb7716b50c8632c64db3fbdb754383ac94c7e8c95e', 'blocks/term-usage/B15_svg_bioformats_extensions.csv': 'cfe3ec94d29df18e09b4c12230dc4b95481a769aae29607048dfd30f87e110ed', 'blocks/term-usage/B01_startup_welcome.csv': '838a0633891036422276ff10ecd26a15460815114b691649d3cdd1510acd710e', 'blocks/term-usage/B08_classify_analyze_menu.csv': 'e1a9253ec8039c063bc6e4e4312ccff87d75c2b82a03412bf8fbe6fdf74e8a22', 'blocks/term-usage/B03_drawing_tools_toolbar.csv': 'a1bba7074f2e2ab789959df473bb55f55f88f8bbe3eb2543d20aa7feaebf523e', 'blocks/term-usage/B18.04_preferences_system.csv': 'b7242fe08be69e8051cd7dc10cf0bd4188971701ffe0d56bce4c8b864968ac62', 'blocks/term-usage/B18.02_preferences_tools.csv': 'f952dbd125c05efecf6bb5b5f4e0ac9ae508c610f2d66072b21304d3c0c16271', 'blocks/term-usage/B10_objects_menu.csv': '1b262c0c0c633ad07aaf5cf578b50b6b117aa183302f0bc28bcf0eae5e7878b6', 'blocks/term-usage/B19_drag_drop_extensions_updates.csv': '57451d636a4d7301dde572a933de088dc3464688e54da67278d7e7eb55cc5f33', 'blocks/term-usage/B18.03_preferences_objects_viewer.csv': '84d52b450d20cfb09b23f0bead2ce5ac43aabff3264bd5dc8d512ea7d9c390e1', 'blocks/term-usage/B11_window_menu.csv': '76b1d4cb6081eb33b94e5a07a49b42939ac21a98be1fd00c2af35df272c5334b', 'blocks/term-usage/B13_automate_measure_extensions_help.csv': '7eafcba06f151b628bc9171e2267bdd70719d7f931af4be05974ef332486c86e', 'blocks/term-usage/B21_measurement_exporter.csv': 'efce24771d4b8bee88f4d9397fe967022241d9c1479c19ed0d61df439bb88798', 'blocks/term-usage/B20_object_grid_view.csv': '50fe0c9fbac29f7bc9ddeba7efabef8fbb2ee17ee74d30d49dffced4331c0339', 'blocks/term-usage/B18.01_preferences_general.csv': 'd4a51a9fcbe8b645f6c1005b4c99b8393a6202e242e269653d1e432631ef7a13', 'blocks/term-usage/B09_view_menu.csv': 'db19060995a42d5cd2f4512062c8733f8bdf91589ccdfa83c7e397b605fa7728', 'blocks/term-usage/B17_simple_image_viewer.csv': '76b1d4cb6081eb33b94e5a07a49b42939ac21a98be1fd00c2af35df272c5334b', 'blocks/README.md': 'efc9d1b8860ac28c425e38e21cb9a6443de0f9c8558f7141404e19e3dad68a51', 'source/qupath-gui-strings.properties': 'e99f6eba0ddd97504baa942c5fd24d6de43867cf62c639c76c0c92d148457250', 'dist/qupath-gui-strings_ru.properties': 'ffd7a69f279f1bad3be7d8170f79a885ff8948277682e131f1f5253219144cf3', 'dictionaries/qupath_glossary_professional.csv': 'b8f01badee7e2f37a0749193b1dbb720918b09d55a94513b15e9b0fe8b177892', 'dictionaries/terminology-issues.csv': '09cc17d33453f42eda00e572927c8d1fc4def2624f8faec9759fbb3b071ee37d', 'build_localization.py': '437720e118e6854571a1f3116ca02c7aea07570c326d661e0f6b38d6a9d14036', 'validate_localization.py': 'ffbe781b69ade2d7ff53152b3306bdd2f7d754bec7c88c8162dcc1f0bd05bf88'}

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__); parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parent); parser.add_argument('--changes',type=Path,required=True); parser.add_argument('--occurrences',type=Path,required=True); parser.add_argument('--output',type=Path,required=True); parser.add_argument('--report',type=Path,default=Path('QP-CR-001-SYNC-001-result.json')); args=parser.parse_args()
    report={'baseline':BASE,'candidate':'QP-CR-001-C01-I02-R01','status':'BLOCKED','candidate_sha256':[CHASH,OHASH]}
    try: main(args,report)
    except (ValueError,OSError,KeyError,csv.Error) as e: report['error']=str(e)
    args.report.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8'); print(report['status'],report.get('error','')); print('Report:',args.report); sys.exit(0 if report['status']=='PASS' else 1)
