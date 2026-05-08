import pandas as pd
import customtkinter as ctk
import os
import random
import urllib.request
from PIL import Image
from io import BytesIO
import threading
import json

# Temel Veri
old_csv_path = r"C:\Users\user\Desktop\LeagueOfLegends\LoL_champions.csv"

# Veriyi Yükle ve Eksik Şampiyonları İnternetten Tamamla
df = pd.read_csv(old_csv_path)

def update_champions_from_riot(df):
    try:
        # En güncel oyun versiyonunu çek
        req_v = urllib.request.Request("https://ddragon.leagueoflegends.com/api/versions.json", headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req_v) as response:
            versions = json.loads(response.read().decode('utf-8'))
            latest_version = versions[0]
            
        # Şampiyon verilerini çek
        req_c = urllib.request.Request(f"https://ddragon.leagueoflegends.com/cdn/{latest_version}/data/en_US/champion.json", headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req_c) as response:
            champ_data = json.loads(response.read().decode('utf-8'))['data']
            
        mevcut_sampiyonlar = df['Name'].str.lower().tolist()
        yeni_sampiyonlar = []
        
        for k, v in champ_data.items():
            name = v['name']
            if name.lower() not in mevcut_sampiyonlar:
                # Yeni şampiyonu keşfettik! Özelliklerini csv'ye uygun hale getir
                tags = ",".join(v['tags'])
                # Tahmini bir koridor ata
                role = "Middle"
                if "Marksman" in tags: role = "Bottom"
                elif "Support" in tags: role = "Support"
                elif "Tank" in tags or "Fighter" in tags: role = "Top,Jungle"
                
                stats = v['stats']
                yeni_sampiyonlar.append({
                    "Name": name,
                    "Role": role,
                    "Tags": tags,
                    "Base HP": stats.get('hp', 600),
                    "Attack damage": stats.get('attackdamage', 60),
                    "Base armor": stats.get('armor', 30),
                    "Base magic resistance": stats.get('spellblock', 30)
                })
        
        if yeni_sampiyonlar:
            df_yeni = pd.DataFrame(yeni_sampiyonlar)
            df = pd.concat([df, df_yeni], ignore_index=True)
            print(f"{len(yeni_sampiyonlar)} yeni şampiyon (Ambessa, Aurora vb.) başarıyla eklendi!")
            
        return df, latest_version
    except Exception as e:
        print(f"Riot API Hatası: {e}")
        return df, "14.8.1"

# Arka planda veriyi güncelliyoruz
df, LATEST_VERSION = update_champions_from_riot(df)

# Arayuz ayarlari
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("dark-blue")

app = ctk.CTk()
app.title("LoL Şampiyon Analiz & Counter")
app.geometry("750x850")
app.configure(fg_color="#0A1428") # LoL Dark Blue Background

# Helper for images
def get_champ_image_url(name):
    overrides = {
        "Wukong": "MonkeyKing", "Renata Glasc": "Renata", "Nunu & Willump": "Nunu",
        "Jarvan IV": "JarvanIV", "Dr. Mundo": "DrMundo", "K'Sante": "KSante",
        "Bel'Veth": "Belveth", "Cho'Gath": "Chogath", "Kai'Sa": "Kaisa",
        "Kha'Zix": "Khazix", "LeBlanc": "Leblanc", "Rek'Sai": "Reksai", "Vel'Koz": "Velkoz"
    }
    url_name = overrides.get(name, name.title().replace(" ", "").replace("'", "").replace(".", ""))
    return f"https://ddragon.leagueoflegends.com/cdn/{LATEST_VERSION}/img/champion/{url_name}.png"

def load_image(url):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            img_data = response.read()
        image = Image.open(BytesIO(img_data))
        return ctk.CTkImage(light_image=image, dark_image=image, size=(60, 60))
    except Exception as e:
        return None

# Baslik
title_label = ctk.CTkLabel(app, text="LEAGUE OF LEGENDS", font=("Arial", 28, "bold"), text_color="#C89B3C")
title_label.pack(pady=(20, 0))
subtitle = ctk.CTkLabel(app, text="ŞAMPİYON & COUNTER SİSTEMİ", font=("Arial", 14), text_color="#A09B8C")
subtitle.pack(pady=(0, 15))

# Sekmeler (Tabview) oluştur
tabview = ctk.CTkTabview(app, width=650, height=200, fg_color="#1E2328", segmented_button_selected_color="#C89B3C", segmented_button_selected_hover_color="#A07B2D")
tabview.pack(pady=5)

tab_koridor = tabview.add("KORİDOR (10 ÖNERİ)")
tab_counter = tabview.add("COUNTER (10 RAKİP)")

# --- TAB 1: KORİDOR VE ROL ---
koridor_label = ctk.CTkLabel(tab_koridor, text="Koridor Seçin:", font=("Arial", 14, "bold"), text_color="#F0E6D2")
koridor_label.grid(row=0, column=0, padx=20, pady=15, sticky="e")

all_roles = set()
for roles in df['Role'].dropna():
    for r in str(roles).split(','): all_roles.add(r.strip())
koridor_options = sorted(list(all_roles))

koridor_combo = ctk.CTkComboBox(tab_koridor, values=koridor_options, width=200, border_color="#C89B3C", button_color="#C89B3C")
koridor_combo.grid(row=0, column=1, padx=20, pady=15, sticky="w")

rol_label = ctk.CTkLabel(tab_koridor, text="Rol Seçin:", font=("Arial", 14, "bold"), text_color="#F0E6D2")
rol_label.grid(row=1, column=0, padx=20, pady=15, sticky="e")

all_tags = set()
for tags in df['Tags'].dropna():
    for t in str(tags).split(','): all_tags.add(t.strip())
rol_options = sorted(list(all_tags))

rol_combo = ctk.CTkComboBox(tab_koridor, values=rol_options, width=200, border_color="#C89B3C", button_color="#C89B3C")
rol_combo.grid(row=1, column=1, padx=20, pady=15, sticky="w")

def koridor_oner():
    secilen_koridor = koridor_combo.get()
    secilen_rol = rol_combo.get()
    filtreli = df[df['Role'].str.contains(secilen_koridor, na=False) & df['Tags'].str.contains(secilen_rol, na=False)]
    
    for widget in result_frame.winfo_children(): widget.destroy()
    
    if filtreli.empty:
        ctk.CTkLabel(result_frame, text="Bu kritere uygun karakter bulunamadı.", text_color="red").pack(pady=20)
    else:
        filtreli = filtreli.sort_values(by=["Base HP", "Attack damage"], ascending=False)
        en_iyi = filtreli.head(10) # 10 ŞAMPİYON!
        ctk.CTkLabel(result_frame, text=f"--- {secilen_koridor} / {secilen_rol} İçin En İyi 10 Seçim ---", font=("Arial", 16, "bold"), text_color="#C89B3C").pack(pady=10)
        
        for idx, row in en_iyi.iterrows():
            display_champion(result_frame, row['Name'], row['Role'], "", row['Base HP'], row['Base armor'], is_counter=False)

buton_koridor = ctk.CTkButton(tab_koridor, text="10 ŞAMPİYON ÖNER", command=koridor_oner, height=40, font=("Arial", 14, "bold"), fg_color="#C89B3C", hover_color="#A07B2D", text_color="#091428")
buton_koridor.grid(row=2, column=0, columnspan=2, pady=10)

# --- TAB 2: COUNTER ÖNERİSİ ---
rakip_label = ctk.CTkLabel(tab_counter, text="Rakip Şampiyonu Girin:", font=("Arial", 14, "bold"), text_color="#F0E6D2")
rakip_label.grid(row=0, column=0, padx=20, pady=25, sticky="e")

rakip_entry = ctk.CTkEntry(tab_counter, placeholder_text="Örn: Fizz, Gragas...", width=200, border_color="#0AC8B9")
rakip_entry.grid(row=0, column=1, padx=20, pady=25, sticky="w")

def display_champion(parent, name, role, wr, hp, armor, is_counter=False):
    card = ctk.CTkFrame(parent, fg_color="#1E2328", corner_radius=10, border_width=1, border_color="#322814")
    card.pack(pady=8, padx=20, fill="x")
    
    url = get_champ_image_url(name)
    img = load_image(url)
    
    if img:
        img_label = ctk.CTkLabel(card, image=img, text="")
        img_label.pack(side="left", padx=15, pady=10)
    else:
        img_label = ctk.CTkLabel(card, text="?", width=60, height=60, fg_color="#091428", corner_radius=5)
        img_label.pack(side="left", padx=15, pady=10)
        
    info_frame = ctk.CTkFrame(card, fg_color="transparent")
    info_frame.pack(side="left", fill="both", expand=True, padx=5, pady=10)
    
    name_label = ctk.CTkLabel(info_frame, text=name.upper(), font=("Arial", 16, "bold"), text_color="#F0E6D2")
    name_label.pack(anchor="w")
    
    if is_counter:
        wr_label = ctk.CTkLabel(info_frame, text=f"Kazanma Oranı: {wr}", font=("Arial", 13, "bold"), text_color="#0AC8B9")
        wr_label.pack(anchor="w", pady=(2,0))
    else:
        role_label = ctk.CTkLabel(info_frame, text=f"Koridor: {role}", font=("Arial", 13), text_color="#A09B8C")
        role_label.pack(anchor="w", pady=(2,0))
        
    stats_label = ctk.CTkLabel(info_frame, text=f"Temel Can: {hp} | Zırh: {armor}", font=("Arial", 12), text_color="#888888")
    stats_label.pack(anchor="w")

def process_counter():
    rakip_isim = rakip_entry.get().strip()
    
    for widget in result_frame.winfo_children(): widget.destroy()
    loading_label = ctk.CTkLabel(result_frame, text="Zeka Motoru Analiz Ediyor...", font=("Arial", 14), text_color="#0AC8B9")
    loading_label.pack(pady=30)
    
    if not rakip_isim:
        loading_label.configure(text="Lütfen bir şampiyon adı girin.", text_color="red")
        return
        
    rakip = df[df['Name'].str.lower() == rakip_isim.lower()]
    if rakip.empty:
        loading_label.configure(text=f"'{rakip_isim}' bulunamadı. Lütfen kontrol edin.", text_color="red")
        return
        
    row = rakip.iloc[0]
    loading_label.destroy()
    
    rakip_tags = str(row['Tags']).split(',')
    rakip_roles = [r.strip() for r in str(row['Role']).split(',')]
    
    # Sınıf (Tag) Avantaj Matrisi: "Kimi yener"
    advantage_matrix = {
        "Assassin": ["Marksman", "Mage"],
        "Fighter": ["Tank", "Assassin"],
        "Mage": ["Fighter", "Marksman"],
        "Marksman": ["Tank", "Fighter"],
        "Tank": ["Assassin", "Mage"],
        "Support": [] 
    }
    
    rakip_weaknesses = []
    for tag, beats in advantage_matrix.items():
        # Eğer rakibin sınıflarından birini yeniyorsa
        if any(r_tag.strip() in beats for r_tag in rakip_tags):
            rakip_weaknesses.append(tag)
            
    # Tüm şampiyonlara Counter Puanı verelim
    counter_list = []
    for idx, c_row in df.iterrows():
        if c_row['Name'] == row['Name']: continue
        
        c_tags = str(c_row['Tags']).split(',')
        c_roles = [r.strip() for r in str(c_row['Role']).split(',')]
        
        # Sadece aynı koridorda denk gelme ihtimali olanları dahil et
        if not any(r in c_roles for r in rakip_roles): continue
        
        score = 50.0 # Taban Win Rate
        
        # Sınıf Avantajı
        for c_t in c_tags:
            c_t = c_t.strip()
            if c_t in rakip_weaknesses:
                score += 3.5 # Avantajlı sınıf bonusu
            # Eğer rakip bizi yeniyorsa
            if c_t in advantage_matrix.get(rakip_tags[0].strip(), []):
                score -= 3.0
                
        # Zırh ve Can dayanıklılık bonusu
        stat_bonus = (c_row['Base HP'] - row['Base HP']) * 0.005 + (c_row['Base armor'] - row['Base armor']) * 0.1
        score += max(min(stat_bonus, 2.5), -2.5) 
        
        counter_list.append({
            'Name': c_row['Name'],
            'Score': score,
            'HP': c_row['Base HP'],
            'Armor': c_row['Base armor']
        })
        
    # Skorlara göre sırala
    counter_list = sorted(counter_list, key=lambda x: x['Score'], reverse=True)[:10]
    
    header = ctk.CTkLabel(result_frame, text=f"--- {row['Name'].upper()} İÇİN EN İYİ 10 COUNTER ---", font=("Arial", 16, "bold"), text_color="#0AC8B9")
    header.pack(pady=10)
    
    for c in counter_list:
        win_rate = f"%{c['Score']:.1f}"
        display_champion(result_frame, c['Name'], "", win_rate, c['HP'], c['Armor'], is_counter=True)

buton_counter = ctk.CTkButton(tab_counter, text="KARAKTERİ BUL VE 10 RAKİP ÖNER", command=process_counter, height=40, font=("Arial", 14, "bold"), fg_color="#0AC8B9", hover_color="#08A094", text_color="#091428")
buton_counter.grid(row=1, column=0, columnspan=2, pady=10)

# --- ORTAK SONUÇ KUTUSU ---
result_label = ctk.CTkLabel(app, text="ÖNERİ SONUÇLARI", font=("Arial", 14, "bold"), text_color="#A09B8C")
result_label.pack(pady=(15, 5))

result_frame = ctk.CTkScrollableFrame(app, width=600, height=350, fg_color="#0A1428", scrollbar_button_color="#C89B3C", scrollbar_button_hover_color="#A07B2D")
result_frame.pack(pady=5, padx=20, fill="both", expand=True)

# Uygulamayi baslat
app.mainloop()
