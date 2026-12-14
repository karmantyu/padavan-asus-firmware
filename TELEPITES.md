# ASUS Padavan – telepítés

[RT-N56U v1.1.0](https://github.com/karmantyu/padavan-asus-firmware/releases/tag/v1.1.0) · [RT-AC1200GU v1.0.0](https://github.com/karmantyu/padavan-asus-firmware/releases/tag/v1.0.0) · [SHA-256 ellenőrzőösszegek](SHA256SUMS)

Ez az útmutató már működő, azonos célmodellre készült Padavan frissítésére szolgál. Gyári ASUS rendszerről történő áttéréshez külön eljárás szükséges.

| Router | Választandó fájl |
|---|---|
| RT-N56U v1 | RT-N56U_Padavan_8c547f908_SSL3510_AWG.trx |
| RT-AC1200GU v1 | RT-AC1200GU_Padavan_8c547f908.trx |
| RT-AC57U v1, H/W A, már RT-AC1200GU Padavannal | RT-AC1200GU_Padavan_8c547f908.trx |

Az RT-N56U v1.1.0 kiadás alapjául szolgáló firmware sikeresen működött a routeren. A fordítási útvonalak és a fordítógép azonosítóinak eltávolítása után újracsomagolt TRX-et külön, offline ellenőriztük. Az új változat OpenSSL 3.5.10-et és AmneziaWG-t tartalmaz, 1 MiB-os SquashFS-blokkokkal.

Az RT-AC1200GU fájl a v1.0.0 kiadásban maradt. RT-AC57U esetén csak a fenti hardverváltozattal és frissítési útvonallal van tapasztalat.

1. Ellenőrizd a címkét és a jelenlegi firmware célmodelljét. Bizonytalanság esetén állj meg.
2. Az **Administration → Settings** oldalon mentsd külön a **Router Settings (NVRAM)** és a **Router Internal Storage** tartalmát. Legyen kéznél a korábbi működő TRX és a modellhez való helyreállítási eljárás.
3. A kiadás **Assets** részéből töltsd le a megfelelő TRX-et. A letöltési mappában PowerShellből ellenőrizd a kiválasztott fájlt. Az alábbi példa az RT-N56U-hoz tartozik.

```powershell
Get-FileHash .\RT-N56U_Padavan_8c547f908_SSL3510_AWG.trx -Algorithm SHA256
```

4. Csak teljes egyezés esetén folytasd. Vezetékes LAN-kapcsolaton nyisd meg az **Administration → Firmware Upgrade** oldalt. Ha a router elutasítja a fájlt, ne erőltesd a frissítést.
5. A teljes újraindulásig biztosítsd a tápellátást. Utána ellenőrizd a hálózatot, a két Wi-Fi sávot és a használt szolgáltatásokat.
