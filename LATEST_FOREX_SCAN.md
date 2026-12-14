# Latest Forex Scan

**Τελευταία ενημέρωση:** 15/12/2026 00:35 (Europe/Athens)

**Pairs:** 28  |  **Aligned:** 26  |  **A+ READY:** 0

**HTF Reversal mode:** ON  |  **Candidates:** 2  |  **READY:** 0

> Το score δείχνει συμφωνία των φίλτρων (/100), **όχι πιθανότητα κέρδους ή επιτυχίας**. Τιμή, EMA50, ADX, δομή, BRC και zones βασίζονται στα ίδια κλεισμένα κεριά Yahoo Finance.

> Το αρχικό μοντέλο υπολογίζει EMA50/ADX/structure/BRC από Yahoo OHLC. **Trend READY/Entry επιτρέπεται μόνο όταν το ανεξάρτητο TradingView Pine audit συμφωνεί** στο ίδιο κλεισμένο OANDA H1, κατεύθυνση, BRC zone και RR. Αν ο έλεγχος TV λείπει ή είναι παλιός, η είσοδος μπλοκάρεται ως TV UNVERIFIED. Το HTF Reversal είναι ξεχωριστό μοντέλο.
> **Δεδομένα:** τα Yahoo OHLC χρησιμοποιούνται για υπολογισμούς μόνο όταν η ώρα και το close του ίδιου κλεισμένου H1 συμφωνούν με ανεξάρτητη αναφορά OANDA (έως 8 pips). Δεν σημαίνει ταύτιση ολόκληρου του ιστορικού.
> Τα D1/H4 σχηματίζονται πλέον σε συνεδρίες Νέας Υόρκης 17:00, με αποκλεισμό των κλειστών ωρών Σαββατοκύριακου. Απαιτείται ακόμη ξεχωριστός έλεγχος ολόκληρου του ιστορικού OHLC.
> Στους πίνακες, η τιμή είναι το close του τελευταίου επαληθευμένου κλεισμένου H1. Δ zone = close μείον H1 zone σε pips (+ πάνω από τη zone, − κάτω από τη zone).

> **W1 / Weekly:** χρησιμοποιείται ως ανώτερο context και εμφανίζεται στο scan. **Δεν αλλάζει** το A+ rule: D1/H4/H1 alignment + EMA50 3/3 + D1/H4 structure + ADX + **confirmation ηλικίας έως 3 κλεισμένων H1 κεριών**, χωρίς ακύρωση ή υπερβολική απόσταση από τη zone + **RR ≥ 1.2**.

## 🟢 ENTRY READY — Trend


> **Πηγές δεδομένων:** Yahoo OHLC + OANDA H1 διασταύρωση. Επαληθευμένα: 27/28 · Απορρίφθηκαν: 1. Για πλήρη εικόνα δες τους λόγους απόρριψης παρακάτω.

| Ζευγάρι | Κατάσταση πηγής |
|---|---|
| GBPNZD | PRICE-MISMATCH |

Κανένα A+ READY στο τρέχον scan.

> Η ένδειξη απαιτεί έλεγχο στο τρέχον chart, spread, ειδήσεων και μεγέθους θέσης πριν από οποιαδήποτε είσοδο.

## OANDA — αυτόματο πρώτο φίλτρο (έως 5 ζευγάρια)

**5 ζευγάρια προς έλεγχο** — δες το [OANDA_SHORTLIST.md](OANDA_SHORTLIST.md). Μόνο ενδείξεις TradingView OANDA, χωρίς BRC/READY. Το report εμφανίζει H1 OANDA timestamps, αλλά δεν έχει επιβεβαιωμένο πλήρες OHLC ιστορικό.

## Weekly Top 5 — 2026-W51 (Europe/Athens)

Η πεντάδα διατηρείται όλη την εβδομάδα· ανανεώνονται score και κατάσταση σε κάθε scan. Μόνο νέο επιβεβαιωμένο setup με RR ≥ 1.2 μπορεί να αντικαταστήσει θέση. Νέα επιλογή γίνεται τη Δευτέρα (ώρα Ελλάδας).

| # | Pair | Dir | Agreement /100 | Κατάσταση | B→R→C | H1 Zone | Τιμή | Απόσταση zone | Κλεισμένο H1 (ώρα Αθήνας) | RR |
|---:|---|---|---:|---|---|---:|---:|---:|---|---:|
| 1 | **AUDJPY** | SHORT | **55.0/100** | **⚪ WAIT** | WAIT NEW RETEST | 104.980 | 104.411 | -56.9 pips | 14/12 23:00–15/12 00:00 | — |
| 2 | **AUDNZD** | SHORT | **54.4/100** | **⚪ WAIT** | WAIT NEW RETEST | 1.20906 | 1.20675 | -23.1 pips | 14/12 23:00–15/12 00:00 | — |
| 3 | **AUDUSD** | SHORT | **65.0/100** | **⚪ WAIT** | BREAK | 0.64868 | 0.64562 | -30.6 pips | 14/12 23:00–15/12 00:00 | — |
| 4 | **CHFJPY** | SHORT | **55.0/100** | **⚪ WAIT** | WAIT NEW RETEST | 186.732 | 186.662 | -7.0 pips | 14/12 23:00–15/12 00:00 | — |
| 5 | **EURJPY** | SHORT | **55.0/100** | **⚪ WAIT** | WAIT NEW RETEST | 173.807 | 173.822 | +1.5 pips | 14/12 23:00–15/12 00:00 | — |

## Νέοι υποψήφιοι για παρακολούθηση — Trend

Νέα ζευγάρια εκτός πεντάδας με agreement score ≥ 70/100 και D1/H4 structure + EMA50 ή setup A/A+. Είναι υποψήφια για παρακολούθηση, όχι σήματα εισόδου· είσοδος εξετάζεται μόνο σε ENTRY READY.

Κανένα νέο ζευγάρι που να περνά τα κριτήρια.

> **Agreement score /100 = βαθμός συμφωνίας φίλτρων, όχι πιθανότητα επιτυχίας.** 🔴 INVALID σημαίνει ότι χάθηκε το alignment ή δεν υπάρχουν αξιόπιστα δεδομένα στο τρέχον scan.

## Όλοι οι τρέχοντες Trend candidates

| # | Pair | Dir | Setup | Bias | EMA50 | D1 Struct | H4 Struct | ADX H4 | ADX H1 | B→R→C | H1 Zone | Τιμή | Δ zone | Κλεισμένο H1 (ώρα Αθήνας) | Entry | SL | TP | RR | Agreement /100 |
|---:|---|---|---|---|---:|---|---|---:|---:|---|---:|---:|---:|---|---:|---:|---:|---:|---:|
| 1 | **AUDCAD** | SHORT | **WATCH** | ALIGNED | 3/3 | BEAR | BEAR | 23.5 | 33.7 | **BREAK** | 0.93323 | 0.93083 | -24.0 pips | 14/12 23:00–15/12 00:00 | — | — | — | **—** | **65.0/100** |
| 2 | **AUDUSD** | SHORT | **WATCH** | ALIGNED | 3/3 | BEAR | BEAR | 39.4 | 50.3 | **BREAK** | 0.64868 | 0.64562 | -30.6 pips | 14/12 23:00–15/12 00:00 | — | — | — | **—** | **65.0/100** |
| 3 | **EURCHF** | LONG | **WATCH** | ALIGNED | 3/3 | BULL | BULL | 20.1 | 11.6 | **BREAK** | 0.93151 | 0.93109 | -4.2 pips | 14/12 23:00–15/12 00:00 | — | — | — | **—** | **58.7/100** |
| 4 | **AUDJPY** | SHORT | **WATCH** | ALIGNED | 3/3 | BEAR | BEAR | 32.2 | 41.3 | **WAIT NEW RETEST** | 104.980 | 104.411 | -56.9 pips | 14/12 23:00–15/12 00:00 | — | — | — | **—** | **55.0/100** |
| 5 | **CHFJPY** | SHORT | **WATCH** | ALIGNED | 3/3 | BEAR | BEAR | 39.1 | 24.1 | **WAIT NEW RETEST** | 186.732 | 186.662 | -7.0 pips | 14/12 23:00–15/12 00:00 | — | — | — | **—** | **55.0/100** |
| 6 | **EURJPY** | SHORT | **WATCH** | ALIGNED | 3/3 | BEAR | BEAR | 17.9 | 32.3 | **WAIT NEW RETEST** | 173.807 | 173.822 | +1.5 pips | 14/12 23:00–15/12 00:00 | — | — | — | **—** | **55.0/100** |
| 7 | **EURUSD** | SHORT | **WATCH** | ALIGNED | 3/3 | BEAR | BEAR | 29.6 | 39.4 | **WAIT NEW RETEST** | 1.07747 | 1.07469 | -27.8 pips | 14/12 23:00–15/12 00:00 | — | — | — | **—** | **55.0/100** |
| 8 | **GBPAUD** | LONG | **WATCH** | ALIGNED | 3/3 | BULL | MIXED | 32.5 | 28.6 | **WAIT FOR BREAK** | 1.99103 | 1.99026 | -7.7 pips | 14/12 23:00–15/12 00:00 | — | — | — | **—** | **55.0/100** |
| 9 | **GBPUSD** | SHORT | **WATCH** | ALIGNED | 3/3 | BEAR | BEAR | 33.6 | 45.8 | **WAIT NEW RETEST** | 1.29026 | 1.28479 | -54.7 pips | 14/12 23:00–15/12 00:00 | — | — | — | **—** | **55.0/100** |
| 10 | **USDCAD** | LONG | **WATCH** | ALIGNED | 3/3 | BULL | BULL | 34.1 | 39.8 | **WAIT NEW RETEST** | 1.44147 | 1.44247 | +10.0 pips | 14/12 23:00–15/12 00:00 | — | — | — | **—** | **55.0/100** |
| 11 | **USDCHF** | LONG | **WATCH** | ALIGNED | 3/3 | BULL | BULL | 28.2 | 32.1 | **WAIT NEW RETEST** | 0.86645 | 0.86670 | +2.5 pips | 14/12 23:00–15/12 00:00 | — | — | — | **—** | **55.0/100** |
| 12 | **USDJPY** | LONG | **WATCH** | ALIGNED | 3/3 | BULL | BULL | 26.1 | 24.7 | **WAIT FOR BREAK** | 161.985 | 161.799 | -18.6 pips | 14/12 23:00–15/12 00:00 | — | — | — | **—** | **55.0/100** |
| 13 | **AUDNZD** | SHORT | **WATCH** | ALIGNED | 3/3 | BULL | BEAR | 47.3 | 49.2 | **WAIT NEW RETEST** | 1.20906 | 1.20675 | -23.1 pips | 14/12 23:00–15/12 00:00 | — | — | — | **—** | **54.4/100** |
| 14 | **NZDUSD** | SHORT | **WATCH** | ALIGNED | 3/3 | BEAR | MIXED | 25.5 | 31.0 | **WAIT FOR BREAK** | 0.53470 | 0.53485 | +1.4 pips | 14/12 23:00–15/12 00:00 | — | — | — | **—** | **53.3/100** |
| 15 | **NZDJPY** | SHORT | **WATCH** | ALIGNED | 3/3 | BEAR | MIXED | 16.4 | 23.2 | **BREAK** | 86.646 | 86.475 | -17.1 pips | 14/12 23:00–15/12 00:00 | — | — | — | **—** | **53.2/100** |
| 16 | **GBPJPY** | SHORT | **WATCH** | ALIGNED | 3/3 | BULL | BEAR | 21.3 | 42.1 | **WAIT NEW RETEST** | 208.177 | 207.844 | -33.3 pips | 14/12 23:00–15/12 00:00 | — | — | — | **—** | **52.7/100** |
| 17 | **GBPCAD** | SHORT | **WATCH** | ALIGNED | 3/3 | BEAR | BEAR | 19.6 | 14.1 | **WAIT NEW RETEST** | 1.85403 | 1.85274 | -12.9 pips | 14/12 23:00–15/12 00:00 | — | — | — | **—** | **51.7/100** |
| 18 | **CADCHF** | LONG | **WATCH** | ALIGNED | 3/3 | BULL | BULL | 15.1 | 10.0 | **WAIT FOR BREAK** | 0.60130 | 0.60062 | -6.8 pips | 14/12 23:00–15/12 00:00 | — | — | — | **—** | **50.3/100** |
| 19 | **EURCAD** | SHORT | **WATCH** | ALIGNED | 3/3 | BEAR | BEAR | 14.0 | 17.5 | **WAIT FOR BREAK** | 1.54728 | 1.54946 | +21.8 pips | 14/12 23:00–15/12 00:00 | — | — | — | **—** | **48.5/100** |
| 20 | **EURNZD** | LONG | **WATCH** | ALIGNED | 3/3 | BULL | BEAR | 19.8 | 22.8 | **WAIT NEW RETEST** | 2.00755 | 2.00870 | +11.5 pips | 14/12 23:00–15/12 00:00 | — | — | — | **—** | **47.9/100** |
| 21 | **EURAUD** | LONG | **WATCH** | ALIGNED | 3/3 | MIXED | MIXED | 32.1 | 33.7 | **WAIT NEW RETEST** | 1.66236 | 1.66426 | +19.0 pips | 14/12 23:00–15/12 00:00 | — | — | — | **—** | **45.5/100** |
| 22 | **NZDCHF** | LONG | **WATCH** | MIXED | 2/3 | BULL | BULL | 25.2 | 29.9 | **WAIT FOR BREAK** | 0.46527 | 0.46324 | -20.3 pips | 14/12 23:00–15/12 00:00 | — | — | — | **—** | **44.4/100** |
| 23 | **NZDCAD** | SHORT | **WATCH** | ALIGNED | 3/3 | BEAR | BULL | 26.3 | 15.8 | **WAIT FOR BREAK** | 0.76984 | 0.77098 | +11.4 pips | 14/12 23:00–15/12 00:00 | — | — | — | **—** | **43.6/100** |
| 24 | **CADJPY** | SHORT | **WATCH** | ALIGNED | 3/3 | BULL | BULL | 29.1 | 28.8 | **WAIT FOR BREAK** | 112.088 | 112.130 | +4.2 pips | 14/12 23:00–15/12 00:00 | — | — | — | **—** | **41.6/100** |
| 25 | **GBPCHF** | LONG | **WATCH** | MIXED | 2/3 | BULL | BULL | 18.9 | 16.4 | **WAIT FOR BREAK** | 1.11580 | 1.11344 | -23.6 pips | 14/12 23:00–15/12 00:00 | — | — | — | **—** | **40.1/100** |
| 26 | **AUDCHF** | SHORT | **WATCH** | ALIGNED | 3/3 | BULL | MIXED | 24.0 | 24.9 | **WAIT FOR BREAK** | 0.55811 | 0.55923 | +11.2 pips | 14/12 23:00–15/12 00:00 | — | — | — | **—** | **37.1/100** |

### Rating detail

| Pair | W1 | D1 | H4 | H1 | Direction |
|---|---|---|---|---|---|
| AUDCAD | SELL | SELL | SELL | SELL | SHORT |
| AUDUSD | STRONG SELL | SELL | SELL | SELL | SHORT |
| EURCHF | BUY | BUY | BUY | STRONG BUY | LONG |
| AUDJPY | SELL | STRONG SELL | SELL | SELL | SHORT |
| CHFJPY | SELL | STRONG SELL | STRONG SELL | STRONG SELL | SHORT |
| EURJPY | SELL | STRONG SELL | SELL | STRONG SELL | SHORT |
| EURUSD | SELL | SELL | SELL | SELL | SHORT |
| GBPAUD | BUY | STRONG BUY | BUY | STRONG BUY | LONG |
| GBPUSD | STRONG SELL | SELL | SELL | SELL | SHORT |
| USDCAD | STRONG BUY | BUY | BUY | STRONG BUY | LONG |
| USDCHF | STRONG BUY | BUY | BUY | STRONG BUY | LONG |
| USDJPY | BUY | BUY | STRONG BUY | BUY | LONG |
| AUDNZD | SELL | STRONG SELL | SELL | SELL | SHORT |
| NZDUSD | SELL | STRONG SELL | STRONG SELL | STRONG SELL | SHORT |
| NZDJPY | STRONG SELL | SELL | STRONG SELL | STRONG SELL | SHORT |
| GBPJPY | SELL | STRONG SELL | SELL | STRONG SELL | SHORT |
| GBPCAD | SELL | SELL | SELL | SELL | SHORT |
| CADCHF | BUY | BUY | BUY | BUY | LONG |
| EURCAD | SELL | SELL | SELL | SELL | SHORT |
| EURNZD | BUY | BUY | STRONG BUY | STRONG BUY | LONG |
| EURAUD | BUY | STRONG BUY | BUY | BUY | LONG |
| NZDCHF | SELL | NEUTRAL | BUY | SELL | LONG |
| NZDCAD | SELL | SELL | SELL | SELL | SHORT |
| CADJPY | SELL | SELL | STRONG SELL | STRONG SELL | SHORT |
| GBPCHF | BUY | BUY | BUY | SELL | LONG |
| AUDCHF | SELL | SELL | SELL | SELL | SHORT |

## Crypto Watch — BTC / ETH / SOL

> Crypto δεδομένα από TradingView Crypto Screener. Το W1 είναι context· η κατεύθυνση εξακολουθεί να απαιτεί D1/H4/H1 alignment.

| Asset | Market | Price | W1 | D1 | H4 | H1 | Direction | W1 Context |
|---|---|---:|---|---|---|---|---|---|
| **BTC** | COINBASE:BTCUSD | 45,695.57 | SELL | SELL | STRONG SELL | STRONG SELL | **SHORT** | ✅ SUPPORTS |
| **ETH** | COINBASE:ETHUSD | 1,389.60 | SELL | SELL | STRONG SELL | STRONG SELL | **SHORT** | ✅ SUPPORTS |
| **SOL** | COINBASE:SOLUSD | 55.3900 | SELL | SELL | STRONG SELL | STRONG SELL | **SHORT** | ✅ SUPPORTS |

## HTF Reversal — ξεχωριστό mode

> Δεν αναμειγνύεται με το A+ Trend. Απαιτεί επιβεβαιωμένο D1 pivot με τουλάχιστον 2 ανεξάρτητες επαφές, H4 δομή προς την αναστροφή και H1 BRC. Όταν η H4 δομή είναι αντίθετη, μένει WATCH με score έως 65. Πριν από το break, ARMED απαιτεί απόσταση έως 1.5× H1 ATR. Το shortlist κρατά score ≥ 75. READY απαιτεί RR ≥ 3.0.
> **Το HTF Reversal Score μετρά συμφωνία context (/100), όχι πιθανότητα κέρδους. ΑΝΑΜΟΝΗ H1 ΕΠΙΒΕΒΑΙΩΣΗΣ / WAIT RETEST / ARMED δεν είναι είσοδος. Entry/SL/TP εμφανίζονται μόνο σε READY, με RR ≥ 3.0.**

| # | Pair | Dir | State | D1 Zone | H4 Struct | Sweep | Reject | Displ. | H1 BRC | H1 Zone | Τιμή | Δ H1 zone | Κλεισμένο H1 (ώρα Αθήνας) | Entry | SL | TP | RR | Context score /100 | Σημείωση |
|---:|---|---|---|---:|---|---:|---:|---:|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| 1 | **EURCHF** | LONG | **WAIT RETEST** | 0.92584 | BULL | ✅ | ✅ | ✅ | BREAK | 0.93151 | 0.93109 | -4.2 pips | 14/12 23:00–15/12 00:00 | — | — | — | — | **97.4/100** | H1 break — περιμένει retest |
| 2 | **EURGBP** | LONG | **ARMED · ΑΝΑΜΟΝΗ BREAK** | 0.83230 | BULL | ✅ | ✅ | ✅ | WAIT FOR BREAK | 0.83640 | 0.83593 | -4.7 pips | 14/12 23:00–15/12 00:00 | — | — | — | — | **87.0/100** | HTF αντίδραση — H1 break κοντά (0.7 ATR) |

_Εκτός shortlist: WATCH 6 | INVALID 10. Δεν θεωρούνται ενεργά candidates._

### Καταστάσεις HTF Reversal

- **WATCH:** η τιμή αντέδρασε σε επιβεβαιωμένη D1 zone, αλλά δεν υπάρχει ακόμη αρκετή H4 επιβεβαίωση.
- **ΑΝΑΜΟΝΗ H1 ΕΠΙΒΕΒΑΙΩΣΗΣ:** έγινε H1 retest και περιμένει νέο κλεισμένο H1 candle να επιβεβαιώσει· δεν είναι είσοδος.
- **ARMED · ΑΝΑΜΟΝΗ BREAK:** ισχυρό HTF context με το απαιτούμενο H1 break έως 1.5× H1 ATR· μπαίνει στο shortlist μόνο με score ≥ 75. Δεν είναι είσοδος.
- **WAIT RETEST:** έγινε H1 break και περιμένει επιστροφή στη broken zone.
- **READY:** fresh confirmation στο τελευταίο κλεισμένο H1 και RR ≥ 3.0 προς την επόμενη D1 zone.
- **INVALID:** παραβίαση D1 zone, ληγμένο H1 setup, υπερβολική απομάκρυνση ή RR < 3.0.
- Απενεργοποίηση χωρίς αφαίρεση κώδικα: `ENABLE_HTF_REVERSAL=false python forex_scanner.py`.

## Όλα τα 28 Forex pairs

| Pair | W1 | D1 | H4 | H1 | Dir | EMA | D1 Struct | H4 Struct | BRC | RR | Quality |
|---|---|---|---|---|---|---:|---|---|---|---:|---:|
| AUDCAD | SELL | SELL | SELL | SELL | SHORT | 3/3 | BEAR | BEAR | BREAK | — | 65.0 |
| AUDCHF | SELL | SELL | SELL | SELL | SHORT | 3/3 | BULL | MIXED | WAIT FOR BREAK | — | 37.1 |
| AUDJPY | SELL | STRONG SELL | SELL | SELL | SHORT | 3/3 | BEAR | BEAR | WAIT NEW RETEST | — | 55.0 |
| AUDNZD | SELL | STRONG SELL | SELL | SELL | SHORT | 3/3 | BULL | BEAR | WAIT NEW RETEST | — | 54.4 |
| AUDUSD | STRONG SELL | SELL | SELL | SELL | SHORT | 3/3 | BEAR | BEAR | BREAK | — | 65.0 |
| CADCHF | BUY | BUY | BUY | BUY | LONG | 3/3 | BULL | BULL | WAIT FOR BREAK | — | 50.3 |
| CADJPY | SELL | SELL | STRONG SELL | STRONG SELL | SHORT | 3/3 | BULL | BULL | WAIT FOR BREAK | — | 41.6 |
| CHFJPY | SELL | STRONG SELL | STRONG SELL | STRONG SELL | SHORT | 3/3 | BEAR | BEAR | WAIT NEW RETEST | — | 55.0 |
| EURAUD | BUY | STRONG BUY | BUY | BUY | LONG | 3/3 | MIXED | MIXED | WAIT NEW RETEST | — | 45.5 |
| EURCAD | SELL | SELL | SELL | SELL | SHORT | 3/3 | BEAR | BEAR | WAIT FOR BREAK | — | 48.5 |
| EURCHF | BUY | BUY | BUY | STRONG BUY | LONG | 3/3 | BULL | BULL | BREAK | — | 58.7 |
| EURGBP | SELL | NEUTRAL | BUY | BUY | — | 0/3 | N/A | N/A | WAIT | — | 0.0 |
| EURJPY | SELL | STRONG SELL | SELL | STRONG SELL | SHORT | 3/3 | BEAR | BEAR | WAIT NEW RETEST | — | 55.0 |
| EURNZD | BUY | BUY | STRONG BUY | STRONG BUY | LONG | 3/3 | BULL | BEAR | WAIT NEW RETEST | — | 47.9 |
| EURUSD | SELL | SELL | SELL | SELL | SHORT | 3/3 | BEAR | BEAR | WAIT NEW RETEST | — | 55.0 |
| GBPAUD | BUY | STRONG BUY | BUY | STRONG BUY | LONG | 3/3 | BULL | MIXED | WAIT FOR BREAK | — | 55.0 |
| GBPCAD | SELL | SELL | SELL | SELL | SHORT | 3/3 | BEAR | BEAR | WAIT NEW RETEST | — | 51.7 |
| GBPCHF | BUY | BUY | BUY | SELL | LONG | 2/3 | BULL | BULL | WAIT FOR BREAK | — | 40.1 |
| GBPJPY | SELL | STRONG SELL | SELL | STRONG SELL | SHORT | 3/3 | BULL | BEAR | WAIT NEW RETEST | — | 52.7 |
| GBPNZD | STRONG BUY | BUY | BUY | STRONG BUY | — | 0/3 | N/A | N/A | WAIT | — | 0.0 |
| GBPUSD | STRONG SELL | SELL | SELL | SELL | SHORT | 3/3 | BEAR | BEAR | WAIT NEW RETEST | — | 55.0 |
| NZDCAD | SELL | SELL | SELL | SELL | SHORT | 3/3 | BEAR | BULL | WAIT FOR BREAK | — | 43.6 |
| NZDCHF | SELL | NEUTRAL | BUY | SELL | LONG | 2/3 | BULL | BULL | WAIT FOR BREAK | — | 44.4 |
| NZDJPY | STRONG SELL | SELL | STRONG SELL | STRONG SELL | SHORT | 3/3 | BEAR | MIXED | BREAK | — | 53.2 |
| NZDUSD | SELL | STRONG SELL | STRONG SELL | STRONG SELL | SHORT | 3/3 | BEAR | MIXED | WAIT FOR BREAK | — | 53.3 |
| USDCAD | STRONG BUY | BUY | BUY | STRONG BUY | LONG | 3/3 | BULL | BULL | WAIT NEW RETEST | — | 55.0 |
| USDCHF | STRONG BUY | BUY | BUY | STRONG BUY | LONG | 3/3 | BULL | BULL | WAIT NEW RETEST | — | 55.0 |
| USDJPY | BUY | BUY | STRONG BUY | BUY | LONG | 3/3 | BULL | BULL | WAIT FOR BREAK | — | 55.0 |

## Πώς διαβάζεται

- **W1 / Weekly:** ανώτερο context. SUPPORTS όταν συμφωνεί με το D1/H4/H1 direction, OPPOSES όταν είναι αντίθετο. Δεν μπλοκάρει μόνο του ένα A+ setup.
- **Κατεύθυνση:** EMA50 slope/close από κλεισμένα Yahoo candles· D1 και H4 ορίζουν την κατεύθυνση, H1 είναι το timing filter. Τα TradingView ratings είναι context.
- **EMA50 3/3:** τιμή και κλίση EMA50 συμφωνούν με την κατεύθυνση και στα 3 TF.
- **D1/H4 Struct:** BULL ή BEAR από ολοκληρωμένα swing highs/lows.
- **ADX:** πάνω από ~20 δείχνει ισχυρότερη τάση· δεν είναι μόνο του σήμα εισόδου.
- **BRC:** break σε επιβεβαιωμένο H1 swing, retest στη ζώνη και confirmation με κλείσιμο πέρα από το high/low του retest candle. READY ισχύει μόνο για confirmation στο τελευταίο ή αμέσως προηγούμενο κλεισμένο H1. Ανοιχτά κεριά αποκλείονται.
- **Entry/SL/TP:** εμφανίζονται μόνο όταν το BRC είναι READY. Entry = τελευταίο κλεισμένο H1, SL = H1 zone ± 0.35×ATR, TP = κοντινότερο ολοκληρωμένο H4 swing target.
- **RR:** ✅ όταν RR ≥ 1.2, ❌ όταν είναι χαμηλότερο. Το A+ READY απαιτεί RR pass.
- **A+ READY (Trend):** απαιτεί συμφωνία Yahoo/OANDA H1 και ανεξάρτητο TradingView Pine audit στα D1/H4/H1 με ίδιο H1/zone/κατεύθυνση. Χωρίς φρέσκια ανεξάρτητη επιβεβαίωση δεν εμφανίζεται Entry. Πριν από trade χρειάζεται οπτικός έλεγχος chart, spread/news και sizing.
