/* National park sites map (EN + TH). Page: /national-park-sites.html, /th/national-park-sites.html
   Positions are approximate (right park, island or bay); confirm exact unit locations with the park office. */
(function () {
  var TH = (document.documentElement.lang || 'en').slice(0, 2) === 'th';
  // key: [name TH, name EN, HQ address TH, HQ address EN, lat, lng, access EN, access TH]
  var P = {
    tp: ["เฉลิมพระเกียรติไทยประจัน", "Chaloem Phrakiat Thai Prachan", "ต.ป่าหวาย อ.สวนผึ้ง จ.ราชบุรี 70180", "Pa Wai, Suan Phueng, Ratchaburi 70180", 13.64, 99.33,
      "By road from Ratchaburi via Chom Bueng – Suan Phueng, about 2 hrs from Bangkok. Ranger units are on forest tracks along the Myanmar border; 4WD and a park escort are needed.",
      "ทางรถยนต์จากราชบุรี ผ่านจอมบึง – สวนผึ้ง ประมาณ 2 ชม. จากกรุงเทพฯ หน่วยพิทักษ์ฯ อยู่บนทางป่าแนวชายแดนเมียนมา ต้องใช้รถขับเคลื่อน 4 ล้อและเจ้าหน้าที่นำทาง"],
    kk: ["แก่งกระจาน", "Kaeng Krachan", "ต.แก่งกระจาน อ.แก่งกระจาน จ.เพชรบุรี 76170", "Kaeng Krachan, Kaeng Krachan, Phetchaburi 76170", 12.80, 99.63,
      "By road from Phetchaburi / Tha Yang to the HQ at Kaeng Krachan dam (about 60 km). Inner units are on a 4WD-only track, closed in the rainy season (about Aug–Oct); permission from the HQ is required.",
      "ทางรถยนต์จากเพชรบุรี/ท่ายาง ถึงที่ทำการฯ ริมเขื่อนแก่งกระจาน (ประมาณ 60 กม.) หน่วยด้านในใช้ได้เฉพาะรถ 4 ล้อ ปิดช่วงฤดูฝน (ประมาณ ส.ค.–ต.ค.) ต้องขออนุญาตที่ทำการก่อน"],
    ew: ["เอราวัณ", "Erawan", "ต.ท่ากระดาน อ.ศรีสวัสดิ์ จ.กาญจนบุรี 71250", "Tha Kradan, Si Sawat, Kanchanaburi 71250", 14.37, 99.14,
      "By road from Kanchanaburi town on Route 3199 (about 65 km, 1 hr 15 min). Outer units by rural road; some need 4WD.",
      "ทางรถยนต์จากตัวเมืองกาญจนบุรี ทางหลวง 3199 (ประมาณ 65 กม. 1 ชม. 15 นาที) หน่วยรอบนอกใช้ถนนชนบท บางจุดต้องใช้รถ 4 ล้อ"],
    tpp: ["ทองผาภูมิ", "Thong Pha Phum", "ต.ปิล็อก อ.ทองผาภูมิ จ.กาญจนบุรี 71180", "Pilok, Thong Pha Phum, Kanchanaburi 71180", 14.64, 98.46,
      "By road: Route 323 to Thong Pha Phum, then the Pilok mountain road (Route 3272), steep and winding — a pickup or 4WD is best, especially in the rain.",
      "ทางรถยนต์: ทางหลวง 323 ถึงทองผาภูมิ แล้วต่อถนนขึ้นปิล็อก (ทางหลวง 3272) ทางชันและคดเคี้ยว ควรใช้รถกระบะหรือรถ 4 ล้อ โดยเฉพาะหน้าฝน"],
    ps: ["ปางสีดา", "Pang Sida", "ต.ท่าเกษม อ.เมืองสระแก้ว จ.สระแก้ว 27000", "Tha Kasem, Mueang Sa Kaeo, Sa Kaeo 27000", 14.10, 102.27,
      "By road from Sa Kaeo town south on Route 3462 (about 27 km). Units further in are on forest tracks.",
      "ทางรถยนต์จากตัวเมืองสระแก้ว ทางหลวง 3462 (ประมาณ 27 กม.) หน่วยด้านในใช้ทางป่า"],
    kl: ["น้ำตกคลองแก้ว", "Namtok Khlong Kaeo", "อ.บ่อไร่ จ.ตราด 23140", "Bo Rai, Trat 23140", 12.50, 102.50,
      "By road from Trat via Bo Rai. Units are on rural roads near the Cambodian border.",
      "ทางรถยนต์จากตราด ผ่านอำเภอบ่อไร่ หน่วยต่าง ๆ อยู่บนถนนชนบทใกล้ชายแดนกัมพูชา"],
    sm: ["เขาแหลมหญ้า-หมู่เกาะเสม็ด", "Khao Laem Ya – Mu Ko Samet", "ต.เพ อ.เมืองระยอง จ.ระยอง 21160", "Phe, Mueang Rayong, Rayong 21160", 12.62, 101.43,
      "HQ on the mainland at Khao Laem Ya near Ban Phe. Islands by boat from Ban Phe pier, 30–45 min; Ko Kudi and Ko Thalu by chartered speedboat.",
      "ที่ทำการบนฝั่งที่เขาแหลมหญ้า ใกล้บ้านเพ ไปเกาะโดยเรือจากท่าเรือบ้านเพ 30–45 นาที เกาะกุฎีและเกาะทะลุต้องเช่าเรือเร็ว"],
    hy: ["น้ำตกห้วยยาง", "Namtok Huai Yang", "ต.ห้วยยาง อ.ทับสะแก จ.ประจวบคีรีขันธ์ 77130", "Huai Yang, Thap Sakae, Prachuap Khiri Khan 77130", 11.62, 99.62,
      "By road: Phetkasem Highway (Route 4) to Thap Sakae, then west on local roads.",
      "ทางรถยนต์: ถนนเพชรเกษม (ทางหลวง 4) ถึงทับสะแก แล้วเลี้ยวไปทางทิศตะวันตก"],
    kb: ["กุยบุรี", "Kui Buri", "ต.หาดขาม อ.กุยบุรี จ.ประจวบคีรีขันธ์ 77150", "Hat Kham, Kui Buri, Prachuap Khiri Khan 77150", 12.10, 99.65,
      "By road: Route 4 to Kui Buri, then west to Hat Kham (about 30 km). Units on park tracks; some are 4WD only.",
      "ทางรถยนต์: ทางหลวง 4 ถึงกุยบุรี แล้วไปทางตะวันตกสู่หาดขาม (ประมาณ 30 กม.) หน่วยอยู่บนทางในอุทยาน บางจุดต้องใช้รถ 4 ล้อ"],
    cp: ["หมู่เกาะชุมพร", "Mu Ko Chumphon", "ต.ปากน้ำ อ.เมืองชุมพร จ.ชุมพร 86120", "Pak Nam, Mueang Chumphon, Chumphon 86120", 10.43, 99.26,
      "HQ near Paknam Chumphon. Island units by chartered boat from Paknam / Thung Wua Laen piers; seas are rough about Nov–Jan.",
      "ที่ทำการใกล้ปากน้ำชุมพร หน่วยบนเกาะต้องเช่าเรือจากท่าเรือปากน้ำ/ทุ่งวัวแล่น คลื่นลมแรงช่วงประมาณ พ.ย.–ม.ค."],
    kg: ["แก่งกรุง", "Kaeng Krung", "อ.วิภาวดี จ.สุราษฎร์ธานี 84180", "Wiphawadi, Surat Thani 84180", 9.12, 98.95,
      "By road from Surat Thani via Ban Ta Khun / Wiphawadi. Remote units by forest track.",
      "ทางรถยนต์จากสุราษฎร์ธานี ผ่านบ้านตาขุน/วิภาวดี หน่วยที่ห่างไกลใช้ทางป่า"],
    at: ["หมู่เกาะอ่างทอง", "Mu Ko Ang Thong", "ที่ทำการเกาะวัวตาหลับ ต.อ่างทอง อ.เกาะสมุย จ.สุราษฎร์ธานี 84140", "Ko Wua Talap, Ang Thong, Ko Samui, Surat Thani 84140", 9.63, 99.68,
      "Boat only: tour or charter boats from Nathon or Mae Nam (Ko Samui) or Don Sak, 1–1.5 hrs. Often closed in Nov–Dec for weather.",
      "ทางเรือเท่านั้น: เรือทัวร์/เรือเช่าจากหน้าทอนหรือแม่น้ำ (เกาะสมุย) หรือดอนสัก 1–1.5 ชม. มักปิดช่วง พ.ย.–ธ.ค. ตามสภาพอากาศ"],
    ng: ["น้ำตกหงาว", "Namtok Ngao", "อ.เมืองระนอง จ.ระนอง 85000", "Mueang Ranong, Ranong 85000", 9.97, 98.65,
      "By road on Phetkasem Highway (Route 4) between Ranong and Kra Buri; the Chumphon-side unit by local road.",
      "ทางรถยนต์ ถนนเพชรเกษม (ทางหลวง 4) ระหว่างระนองกับกระบุรี หน่วยฝั่งชุมพรใช้ถนนท้องถิ่น"],
    sr: ["หมู่เกาะสุรินทร์", "Mu Ko Surin", "ที่ทำการบนฝั่ง ต.คุระ อ.คุระบุรี จ.พังงา 82150", "Mainland office, Khura, Khura Buri, Phang Nga 82150", 9.21, 98.33,
      "Boat only from Khuraburi pier, speedboat about 1 hr 15 min (60 km). Park open about mid-Oct to mid-May only.",
      "ทางเรือเท่านั้น จากท่าเรือคุระบุรี เรือเร็วประมาณ 1 ชม. 15 นาที (60 กม.) เปิดเฉพาะประมาณกลาง ต.ค. – กลาง พ.ค."],
    ls: ["แหลมสน", "Laem Son", "ต.บางแก้ว อ.กะเปอร์ จ.ระนอง 85120", "Bang Kaeo, Kapoe, Ranong 85120", 9.58, 98.42,
      "HQ by road via Route 4 at Kapoe. Ko Phayam by ferry or speedboat from Ranong (Saphan Pla) pier, 40 min–2 hrs.",
      "ที่ทำการไปทางรถยนต์ ทางหลวง 4 ที่กะเปอร์ เกาะพยามไปโดยเรือโดยสาร/เรือเร็วจากท่าเรือสะพานปลาระนอง 40 นาที–2 ชม."],
    rn: ["หมู่เกาะระนอง", "Mu Ko Ranong", "ต.ปากน้ำ อ.เมืองระนอง จ.ระนอง 85000", "Pak Nam, Mueang Ranong, Ranong 85000", 9.94, 98.59,
      "Boat only: from Ranong (Saphan Pla) pier to Ko Chang, about 1 hr; fewer boats May–Oct.",
      "ทางเรือเท่านั้น: จากท่าเรือสะพานปลาระนองไปเกาะช้าง ประมาณ 1 ชม. เรือน้อยลงช่วง พ.ค.–ต.ค."],
    pn: ["อ่าวพังงา", "Ao Phang Nga", "ต.เกาะปันหยี อ.เมืองพังงา จ.พังงา 82000", "Ko Panyi, Mueang Phang Nga, Phang Nga 82000", 8.38, 98.51,
      "HQ by road from Phang Nga town (Tha Dan). Ko Lawa Yai and Ko Boi Yai by long-tail or speedboat from Tha Dan or Phuket piers.",
      "ที่ทำการไปทางรถยนต์จากตัวเมืองพังงา (ท่าด่าน) เกาะละวะใหญ่และเกาะโบยใหญ่ไปโดยเรือหางยาว/เรือเร็วจากท่าด่านหรือท่าเรือภูเก็ต"],
    lp: ["เขาลำปี-หาดท้ายเหมือง", "Khao Lampi – Hat Thai Mueang", "ต.ท้ายเหมือง อ.ท้ายเหมือง จ.พังงา 82120", "Thai Mueang, Thai Mueang, Phang Nga 82120", 8.43, 98.26,
      "By road on Route 4 to Thai Mueang, then the beach road.",
      "ทางรถยนต์ ทางหลวง 4 ถึงท้ายเหมือง แล้วต่อถนนเลียบชายหาด"],
    pp: ["หาดนพรัตน์ธารา-หมู่เกาะพีพี", "Hat Noppharat Thara – Mu Ko Phi Phi", "ต.อ่าวนาง อ.เมืองกระบี่ จ.กระบี่ 81180", "Ao Nang, Mueang Krabi, Krabi 81180", 8.04, 98.81,
      "HQ at Hat Noppharat Thara by road. Phi Phi sites by ferry or speedboat from Krabi (Khlong Jilad), Ao Nang or Phuket; Maya Bay has set opening periods. Thale Waek by long-tail from Ao Nang.",
      "ที่ทำการที่หาดนพรัตน์ธาราไปทางรถยนต์ หมู่เกาะพีพีไปโดยเรือจากท่าเรือคลองจิหลาด อ่าวนาง หรือภูเก็ต อ่าวมาหยามีช่วงเปิด-ปิดตามประกาศ ทะเลแหวกไปเรือหางยาวจากอ่าวนาง"],
    tt: ["ตะรุเตา", "Tarutao", "ต.ปากน้ำ อ.ละงู จ.สตูล 91110 (ท่าเรือปากบารา)", "Pak Nam, La-ngu, Satun 91110 (Pak Bara pier)", 6.86, 99.72,
      "Boat only from Pak Bara pier to Ao Phante Malaka on Ko Tarutao, about 1 hr. Park closes about mid-May to mid-Oct.",
      "ทางเรือเท่านั้น จากท่าเรือปากบาราไปอ่าวพันเตมะละกา เกาะตะรุเตา ประมาณ 1 ชม. ปิดประมาณกลาง พ.ค. – กลาง ต.ค."],
    pt: ["หมู่เกาะเภตรา", "Mu Ko Phetra", "ต.ปากน้ำ อ.ละงู จ.สตูล 91110", "Pak Nam, La-ngu, Satun 91110", 6.87, 99.73,
      "Boat only: long-tail or speedboat from Pak Bara pier to Ko Lidi, about 20–30 min.",
      "ทางเรือเท่านั้น: เรือหางยาว/เรือเร็วจากท่าเรือปากบาราไปเกาะลิดี ประมาณ 20–30 นาที"],
    lt: ["หมู่เกาะลันตา", "Mu Ko Lanta", "ต.เกาะลันตาใหญ่ อ.เกาะลันตา จ.กระบี่ 81150", "Ko Lanta Yai, Ko Lanta, Krabi 81150", 7.48, 99.09,
      "Ko Lanta by road with car ferries. Ko Rok from Lanta by speedboat, about 1 hr; Ko Ngai by boat from Lanta or Pak Meng (Trang). Rough seas May–Oct.",
      "เกาะลันตาไปทางรถยนต์และแพขนานยนต์ เกาะรอกจากลันตาโดยเรือเร็วประมาณ 1 ชม. เกาะไหงไปเรือจากลันตาหรือปากเมง (ตรัง) คลื่นแรงช่วง พ.ค.–ต.ค."],
    cm: ["หาดเจ้าไหม", "Hat Chao Mai", "ต.ไม้ฝาด อ.สิเกา จ.ตรัง 92150", "Mai Fat, Sikao, Trang 92150", 7.38, 99.35,
      "Ko Kradan by long-tail or speedboat from Pak Meng or Hat Yao pier, about 30–45 min.",
      "เกาะกระดานไปเรือหางยาว/เรือเร็วจากท่าเรือปากเมงหรือหาดยาว ประมาณ 30–45 นาที"]
  };
  var U = 'หน่วยพิทักษ์อุทยานแห่งชาติที่ ';
  // [row, code, park, unit, province TH, province EN, lat, lng, boat]
  var S = [
    [1, "48-12", "tp", U + "ทจ.1 (ห้วยต้นหาง)", "ราชบุรี", "Ratchaburi", 13.55, 99.27, 0],
    [2, "48-13", "tp", U + "ทจ.2 (บางกะม่า)", "ราชบุรี", "Ratchaburi", 13.71, 99.25, 0],
    [3, "48-14", "tp", U + "ทจ.3 (ตากแดด)", "ราชบุรี", "Ratchaburi", 13.60, 99.19, 0],
    [4, "48-16", "kk", U + "กจ.5 (เขาพุพูล)", "เพชรบุรี", "Phetchaburi", 12.86, 99.50, 0],
    [5, "48-20", "kk", U + "กจ.13 (เขาใบลาน)", "เพชรบุรี", "Phetchaburi", 12.96, 99.44, 0],
    [6, "48-18", "kk", U + "กจ.9 (เขาดอกไม้)", "เพชรบุรี", "Phetchaburi", 12.76, 99.40, 0],
    [7, "48-11", "ew", U + "อว.7 (หนองบอน)", "กาญจนบุรี", "Kanchanaburi", 14.50, 99.08, 0],
    [8, "48-8", "tpp", "แหล่งท่องเที่ยวเนินกูดดอย-ช้างเผือก*", "กาญจนบุรี", "Kanchanaburi", 14.66, 98.45, 0],
    [9, "48-9", "ew", U + "อว.3 (วังบาดาล)", "กาญจนบุรี", "Kanchanaburi", 14.45, 99.22, 0],
    [10, "48-10", "ew", U + "อว.5 (ผาลั่น)", "กาญจนบุรี", "Kanchanaburi", 14.29, 99.05, 0],
    [11, "48-2", "ps", U + "ปด.12 (บุตาโปด)", "สระแก้ว", "Sa Kaeo", 14.04, 102.40, 0],
    [12, "48-1", "ps", U + "ปด.10 (วังครก)", "สระแก้ว", "Sa Kaeo", 14.16, 102.15, 0],
    [13, "48-4", "kl", U + "คก.2 (น้ำตกทับกะได)", "ตราด", "Trat", 12.45, 102.56, 0],
    [14, "48-5", "kl", U + "คก.3 (เขาพลู)", "ตราด", "Trat", 12.56, 102.45, 0],
    [15, "48-3", "kl", U + "คก.1 (ธารหินดาษ)", "ตราด", "Trat", 12.40, 102.46, 0],
    [16, "48-6", "sm", U + "ญส.3 (เกาะกุฎี)", "ระยอง", "Rayong", 12.535, 101.42, 1],
    [17, "48-7", "sm", "หน่วยพิทักษ์อุทยานแห่งชาติชั่วคราวเกาะทะลุ", "ระยอง", "Rayong", 12.58, 101.37, 1],
    [18, "48-19", "kk", U + "กจ.10 (ห้วยแม่สะเลียง)", "เพชรบุรี", "Phetchaburi", 12.70, 99.34, 0],
    [19, "48-15", "kk", U + "กจ.21 (แคมป์ปนก)", "เพชรบุรี", "Phetchaburi", 12.64, 99.50, 0],
    [20, "48-21", "kk", U + "กจ.19 (เขาพะเนินทุ่ง)", "เพชรบุรี", "Phetchaburi", 13.00, 99.36, 0],
    [21, "48-22", "kk", U + "กจ.20 (ห้วยคมกฤช)", "เพชรบุรี", "Phetchaburi", 12.90, 99.30, 0],
    [22, "48-17", "kk", U + "กจ.8 (ห้วยโสก)", "เพชรบุรี", "Phetchaburi", 12.59, 99.38, 0],
    [23, "48-26", "hy", U + "2 (น้ำตกขาอ่อน)", "ประจวบคีรีขันธ์", "Prachuap Khiri Khan", 11.68, 99.57, 0],
    [24, "48-23", "kb", U + "กร.2 (ลาโหรง)", "ประจวบคีรีขันธ์", "Prachuap Khiri Khan", 12.05, 99.55, 0],
    [25, "48-24", "kb", U + "กร.4 (หุบมะซาง)", "ประจวบคีรีขันธ์", "Prachuap Khiri Khan", 12.16, 99.50, 0],
    [26, "48-25", "kb", U + "กร.6 (แพรกตะลุย)", "ประจวบคีรีขันธ์", "Prachuap Khiri Khan", 11.99, 99.45, 0],
    [27, "48-27", "cp", U + "มพ.2 (เกาะกุลา)", "ชุมพร", "Chumphon", 10.52, 99.42, 1],
    [28, "48-30", "kg", U + "กก.6 (ทับทหาร)", "สุราษฎร์ธานี", "Surat Thani", 9.05, 98.84, 0],
    [29, "48-29", "kg", U + "กก.5 (บางจา)", "สุราษฎร์ธานี", "Surat Thani", 9.20, 98.80, 0],
    [30, "48-31", "kg", U + "กก.7 (คลองงัน)", "สุราษฎร์ธานี", "Surat Thani", 8.99, 99.00, 0],
    [31, "48-32", "at", "อ่าวตา... (เกาะวัวตาหลับ)*", "สุราษฎร์ธานี", "Surat Thani", 9.63, 99.68, 1],
    [32, "48-35", "ng", U + "นง.6 (ทับขอน)", "ชุมพร", "Chumphon", 10.08, 98.72, 0],
    [33, "48-36", "sr", U + "มส.3 (อ่าวช่องขาด)", "พังงา", "Phang Nga", 9.42, 97.87, 1],
    [34, "48-37", "sr", U + "มส.4 (หาดไม้งาม)", "พังงา", "Phang Nga", 9.445, 97.855, 1],
    [35, "48-34", "ls", U + "หส.2 (เขาปากเตรียม)", "ระนอง", "Ranong", 9.55, 98.44, 0],
    [36, "48-28", "rn", U + "รน.1 (เกาะช้าง)", "ระนอง", "Ranong", 9.82, 98.43, 1],
    [37, "48-33", "ls", "เกาะพยาม (อ่าวเขาควาย)*", "ระนอง", "Ranong", 9.74, 98.38, 1],
    [38, "48-43", "pn", U + "อพ.1 (เกาะละวะใหญ่)", "พังงา", "Phang Nga", 8.21, 98.56, 1],
    [39, "48-44", "pn", U + "อพ.3 (เกาะโบยใหญ่)", "พังงา", "Phang Nga", 8.13, 98.48, 1],
    [40, "48-45", "lp", U + "ลป.3 (ปาง)", "พังงา", "Phang Nga", 8.50, 98.28, 0],
    [41, "48-40", "pp", U + "พพ.3 (เกาะไม้ไผ่)", "กระบี่", "Krabi", 7.82, 98.81, 1],
    [42, "48-41", "pp", U + "พพ.5 (อ่าวมาหยา)", "กระบี่", "Krabi", 7.678, 98.766, 1],
    [43, "48-42", "pp", "ศูนย์บริการข้อมูลข่าวสารทะเลแหวก", "กระบี่", "Krabi", 7.96, 98.81, 1],
    [44, "48-46", "tt", "เขตจัดการอุทยานแห่งชาติที่ 2 (อ่าวพันเตมะละกา)", "สตูล", "Satun", 6.70, 99.64, 1],
    [45, "48-47", "pt", U + "ภต.2 (เกาะลิดี)", "สตูล", "Satun", 6.79, 99.76, 1],
    [46, "48-38", "lt", U + "ลต.1 (เกาะรอก)", "กระบี่", "Krabi", 7.22, 99.07, 1],
    [47, "48-39", "lt", U + "ลต.2 (เกาะไหง)", "กระบี่", "Krabi", 7.41, 99.20, 1],
    [48, "48-48", "cm", U + "จม.3 (เกาะกระดาน)", "ตรัง", "Trang", 7.31, 99.25, 1]
  ];
  var T = TH ? {road: "ทางรถ", boat: "ทางเรือ (เกาะ)", park: "อุทยานแห่งชาติ", hq: "ที่ทำการอุทยานแห่งชาติ", access: "การเดินทาง", pos: "พิกัดโดยประมาณ", dir: "นำทางไปที่ทำการอุทยาน", find: "ค้นหาหน่วยนี้ใน Google Maps", units: "หน่วยในรายการ", hqTag: "ที่ทำการอุทยาน", allP: "ทุกจังหวัด", allA: "ทุกการเดินทาง"}
    : {road: "Road", boat: "Boat (island)", park: "National park", hq: "Park head office", access: "Access", pos: "Approx. position", dir: "Directions to park HQ", find: "Search this unit on Google Maps", units: "Sites in this list", hqTag: "Park HQ", allP: "All provinces", allA: "All access"};
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return {"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"}[c]; }); }
  function $(i) { return document.getElementById(i); }
  function pn(k) { return TH ? P[k][0] : P[k][1]; }
  function pa(k) { return TH ? P[k][2] : P[k][3]; }
  function px(k) { return TH ? P[k][7] : P[k][6]; }
  function pr(s) { return TH ? s[4] : s[5]; }
  var gm = function (la, ln) { return "https://www.google.com/maps/dir/?api=1&destination=" + la + "," + ln; };
  var gs = function (q) { return "https://www.google.com/maps/search/?api=1&query=" + encodeURIComponent(q); };
  var map = L.map("npmap", {scrollWheelZoom: false, zoomSnap: .25}).fitBounds([[6.3, 97.6], [14.9, 102.7]]);
  L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {maxZoom: 17, attribution: "&copy; OpenStreetMap contributors"}).addTo(map);
  var mk = {};
  Object.keys(P).forEach(function (k) {
    L.circleMarker([P[k][4], P[k][5]], {radius: 5, color: "#0A1230", weight: 2, fillColor: "#fff", fillOpacity: 1}).addTo(map)
      .bindTooltip(T.hqTag + " · " + pn(k)).on("click", function () { showPark(k); });
  });
  S.forEach(function (s) {
    mk[s[0]] = L.circleMarker([s[6], s[7]], {radius: 8, color: "#fff", weight: 1.5, fillColor: s[8] ? "#2563EB" : "#5B5BD6", fillOpacity: .95}).addTo(map)
      .bindTooltip(s[0] + ". " + s[3]).on("click", function () { show(s); });
  });
  function show(s) {
    var k = s[2];
    $("npinfo").innerHTML = '<span class="nptag' + (s[8] ? ' isl' : '') + '">' + (s[8] ? T.boat : T.road) + '</span><span class="nptag dk">' + esc(s[1]) + '</span>' +
      '<h3>' + s[0] + '. ' + esc(s[3]) + '</h3><dl><dt>' + T.park + '</dt><dd>' + esc(pn(k)) + ' · ' + esc(pr(s)) + '</dd>' +
      '<dt>' + T.hq + '</dt><dd>' + esc(pa(k)) + '</dd><dt>' + T.access + '</dt><dd>' + esc(px(k)) + '</dd>' +
      '<dt>' + T.pos + '</dt><dd>' + s[6].toFixed(3) + ', ' + s[7].toFixed(3) + '</dd>' +
      '<dd><a href="' + gm(P[k][4], P[k][5]) + '" target="_blank" rel="noopener">' + T.dir + '</a><br><a href="' + gs(s[3].replace('*', '') + ' ' + P[k][0]) + '" target="_blank" rel="noopener">' + T.find + '</a></dd></dl>';
    map.flyTo([s[6], s[7]], Math.max(map.getZoom(), 9), {duration: .6});
  }
  function showPark(k) {
    var u = S.filter(function (s) { return s[2] === k; });
    $("npinfo").innerHTML = '<span class="nptag dk">' + T.hqTag + '</span><h3>' + esc(pn(k)) + '</h3><dl><dt>' + T.hq + '</dt><dd>' + esc(pa(k)) + '</dd><dt>' + T.access + '</dt><dd>' + esc(px(k)) + '</dd><dt>' + T.units + '</dt><dd>' +
      u.map(function (s) { return s[0] + '. ' + esc(s[3]); }).join('<br>') + '</dd><dd><a href="' + gm(P[k][4], P[k][5]) + '" target="_blank" rel="noopener">' + T.dir + '</a></dd></dl>';
  }
  var provs = [];
  S.forEach(function (s) { if (provs.indexOf(pr(s)) < 0) provs.push(pr(s)); });
  $("npfp").innerHTML = '<option value="">' + T.allP + '</option>' + provs.map(function (p) { return '<option>' + esc(p) + '</option>'; }).join('');
  $("npfa").innerHTML = '<option value="">' + T.allA + '</option><option value="road">' + T.road + '</option><option value="boat">' + T.boat + '</option>';
  function render() {
    var q = $("npq").value.trim().toLowerCase(), fp = $("npfp").value, fa = $("npfa").value;
    var rows = S.filter(function (s) {
      return (!fp || pr(s) === fp) && (!fa || (fa === "boat") === !!s[8]) &&
        (!q || (s[3] + P[s[2]][0] + P[s[2]][1] + s[4] + s[5] + s[1]).toLowerCase().indexOf(q) >= 0);
    });
    $("nptb").innerHTML = rows.map(function (s) {
      return '<tr data-r="' + s[0] + '"' + (s[8] ? ' class="isl"' : '') + '><td>' + s[0] + '</td><td>' + esc(s[1]) + '</td><td>' + esc(pn(s[2])) + '</td><td>' + esc(s[3]) + '</td><td>' + esc(pr(s)) + '</td><td>' + (s[8] ? T.boat : T.road) + '</td></tr>';
    }).join('');
    S.forEach(function (s) { var on = rows.indexOf(s) >= 0; mk[s[0]].setStyle({opacity: on ? 1 : .15, fillOpacity: on ? .95 : .15}); });
  }
  $("nptb").addEventListener("click", function (e) {
    var tr = e.target.closest("tr"); if (!tr) return;
    var s = S.filter(function (x) { return x[0] == tr.getAttribute("data-r"); })[0];
    show(s); $("npmap").scrollIntoView({behavior: "smooth", block: "center"});
  });
  ["npq", "npfp", "npfa"].forEach(function (id) { $(id).addEventListener("input", render); });
  render();
})();
