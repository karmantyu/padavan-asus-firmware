# ASUS Padavan – telepítés

[v1.3.0](https://github.com/karmantyu/padavan-asus-firmware/releases/tag/v1.3.0) · [SHA-256](SHA256SUMS)

Ez az útmutató már működő, azonos célmodellre készült Padavan frissítésére szolgál. Gyári ASUS rendszerről történő áttéréshez külön eljárás szükséges.

| Router | Választandó fájl |
|---|---|
| RT-N56U v1 | [RT-N56U_Padavan_107.trx](https://github.com/karmantyu/padavan-asus-firmware/releases/download/v1.3.0/RT-N56U_Padavan_107.trx) |
| RT-AC1200GU v1 | [RT-AC1200GU_Padavan_107_rqbit.trx](https://github.com/karmantyu/padavan-asus-firmware/releases/download/v1.3.0/RT-AC1200GU_Padavan_107_rqbit.trx) |
| RT-AC57U v1, H/W A, már RT-AC1200GU Padavannal | [RT-AC1200GU_Padavan_107_rqbit.trx](https://github.com/karmantyu/padavan-asus-firmware/releases/download/v1.3.0/RT-AC1200GU_Padavan_107_rqbit.trx) |

A v1.3.0 mindkét képe OpenSSL 3.5.10-et tartalmaz. A készítő mindkét változatot telepítette és működőképesnek találta.

RT-AC57U esetén csak a fenti hardverváltozattal és frissítési útvonallal van tapasztalat.

Az AC változatban a Transmission és az Aria2 helyét az rqbit 9.1.0 veszi át. Frissítés előtt állítsd le a régi klienseket, és mentsd az USB-adatokat. A korábbi feladatok átvitele kézi.

1. Ellenőrizd a címkét és a jelenlegi firmware célmodelljét. Bizonytalanság esetén állj meg.
2. Az **Administration → Settings** oldalon mentsd külön a **Router Settings (NVRAM)** és a **Router Internal Storage** tartalmát. Legyen kéznél a korábbi működő TRX és a modellhez való helyreállítási eljárás.
3. A kiadás **Assets** részéből töltsd le a megfelelő TRX-et. A letöltési mappában PowerShellből ellenőrizd a kiválasztott fájlt. Az alábbi példa az RT-N56U-hoz tartozik.

```powershell
Get-FileHash .\RT-N56U_Padavan_107.trx -Algorithm SHA256
```

4. Csak teljes egyezés esetén folytasd. Vezetékes LAN-kapcsolaton nyisd meg az **Administration → Firmware Upgrade** oldalt. Ha a router elutasítja a fájlt, ne erőltesd a frissítést.
5. A teljes újraindulásig biztosítsd a tápellátást. Utána ellenőrizd a hálózatot, a két Wi-Fi sávot és a használt szolgáltatásokat.


## rqbit az AC modellen

Az **USB Application → Common Setting** oldalon válassz írható meghajtót és mappát a **Save drive** és **Browse folders** gombokkal. Az **Apply** után indítsd a klienst a **Start** gombbal. A WebUI alapértelmezett portja 3030, a kapcsolati port 4240, a DHT UDP-port 23378. A WebUI csak megbízható helyi hálózatról legyen elérhető.

Az **Administration → Settings** oldalon ellenőrizheted a tárhelyet. A helyi beállításmentés belépési adatokat tartalmazhat. Az USB-meghajtó `.padavan-rqbit` mappáját és a letöltéseket külön mentsd.
