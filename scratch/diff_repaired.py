import zipfile
import xml.etree.ElementTree as ET

f_orig = r'C:\Users\shrey\CivicLens\scratch\test_fixed_order.docx'
f_rep = r'C:\Users\shrey\CivicLens\scratch\repaired.docx'

with zipfile.ZipFile(f_orig) as z1, zipfile.ZipFile(f_rep) as z2:
    names1 = set(z1.namelist())
    names2 = set(z2.namelist())
    print("Files in orig but not rep:", names1 - names2)
    print("Files in rep but not orig:", names2 - names1)
    
    xml1 = z1.read('word/document.xml').decode('utf-8')
    xml2 = z2.read('word/document.xml').decode('utf-8')
    
    print(f"xml1 len: {len(xml1)}, xml2 len: {len(xml2)}")

    # Check sectPr in both
    tree1 = ET.fromstring(xml1)
    tree2 = ET.fromstring(xml2)
    ns_w = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
    
    sects1 = tree1.findall(f'.//{{{ns_w}}}sectPr')
    sects2 = tree2.findall(f'.//{{{ns_w}}}sectPr')
    print(f"sects1 count: {len(sects1)}, sects2 count: {len(sects2)}")
    
    for i in range(min(len(sects1), len(sects2))):
        s1_str = ET.tostring(sects1[i], encoding='unicode')
        s2_str = ET.tostring(sects2[i], encoding='unicode')
        if s1_str != s2_str:
            print(f"Diff in sect {i}:")
            print("  ORIG:", s1_str[:150])
            print("  REP :", s2_str[:150])
            break

