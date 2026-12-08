#!/usr/bin/env bash
# Paper 2 (frozen plan v3): downloads not already in paper2/raw/. All free/public. Run from paper2/.
# Log of what was fetched (with dates) -> raw2/DOWNLOAD_LOG.txt
set -u
mkdir -p raw2 raw2/acs09 raw2/qcewq; cd raw2
U="curl -sL -A Mozilla/5.0 --max-time 1800 --retry 3"
log(){ echo "$(date -u +%FT%TZ) $1 $(stat -c %s "$2" 2>/dev/null || echo MISSING) $3" >> DOWNLOAD_LOG.txt; }
g(){ [ -s "$1" ] || $U -o "$1" "$2"; log "$1" "$1" "$2"; }

# --- plan step 1: registration-time downloads ---
g eia_lowperm_plays.zip https://www.eia.gov/maps/map_data/TightOil_ShaleGas_Plays_Lower48_EIA.zip   # "Low permeability oil and natural gas play boundaries", release 2019-10-08
g stf1c7us.dbf.zip https://www2.census.gov/census_1990/stf1c/stf1c7us.dbf.zip   # 1990 STF1C (national file incl. counties), segment 7 = H003 TENURE
g stf1stru.dbf https://www2.census.gov/census_1990/stf1c/stf1stru.dbf
g tables90.dbf https://www2.census.gov/census_1990/stf1c/tables.dbf
# CBP 2007 is already in raw/cbp07co.zip; 2005-06 for the E2 average check
g cbp05co.zip https://www2.census.gov/programs-surveys/cbp/datasets/2005/cbp05co.zip
g cbp06co.zip https://www2.census.gov/programs-surveys/cbp/datasets/2006/cbp06co.zip

# --- Census 2000 SF1 national file (contains county summary level 050) ---
for f in usgeo_uf1.zip us00001_uf1.zip us00037_uf1.zip; do g $f https://www2.census.gov/census_2000/datasets/Summary_File_1/0Final_National/$f; done
# USA Counties compendium (SF1 1990/2000 complete-count tenure, NH white 2000) - cross-check source
g usac_mastdata.xls https://www2.census.gov/library/publications/2011/compendia/usa-counties/excel/Mastdata.xls
for f in HSG01 HSG02 HSG03 HSG04 HSG05 POP01 POP02 POP03; do g usac_$f.xls https://www2.census.gov/library/publications/2011/compendia/usa-counties/excel/$f.xls; done

# --- SUSB county totals (E1-pre 2004-06, placebo exposure 2002, persistence 2014) + 2015 county x 3-digit ---
for y in 2002 2004 2005 2006; do g susb_county_totals_$y.xls https://www2.census.gov/programs-surveys/susb/tables/$y/county_totals_$y.xls; done
g susb_county_totals_2014.xlsx https://www2.census.gov/programs-surveys/susb/tables/2014/county_totals_2014.xlsx
g susb_county_3digitnaics_2015.xlsx https://www2.census.gov/programs-surveys/susb/tables/2015/county_3digitnaics_2015.xlsx

# --- population ---
P=https://www2.census.gov/programs-surveys/popest/datasets
g co-est00int-agesex-5yr.csv $P/2000-2010/intercensal/county/co-est00int-agesex-5yr.csv
g co-est00int-tot.csv $P/2000-2010/intercensal/county/co-est00int-tot.csv
g cc-est2022-agesex-all.csv $P/2020-2022/counties/asrh/cc-est2022-agesex-all.csv

# --- geography ---
g Gaz_counties_national_2010.zip https://www2.census.gov/geo/docs/maps-data/data/gazetteer/Gaz_counties_national.zip
g cz00_eqv_v1.xls https://ers.usda.gov/sites/default/files/_laserfiche/DataFiles/48457/cz00_eqv_v1.xls
g 99mfips.txt https://www2.census.gov/programs-surveys/metro-micro/geographies/reference-files/1999/historical-delineation-files/99mfips.txt
g 99nfips.txt https://www2.census.gov/programs-surveys/metro-micro/geographies/reference-files/1999/historical-delineation-files/99nfips.txt
g saiz_housing_supply.zip "https://drive.google.com/uc?id=1RnTT3f6w2LHjH7iPKnXqlTTkeHeMQ8ea&export=download"

# --- FDIC financials (community-bank flag CB, assets), June 30 2007 ---
for off in 0 10000; do g fdic_fin_20070630_$off.json "https://api.fdic.gov/banks/financials?filters=REPDTE:20070630&fields=CERT,CB,ASSET&limit=10000&offset=$off"; done

# --- ACS 2018-22 table-based files ---
T=https://www2.census.gov/programs-surveys/acs/summary_file/2022/table-based-SF/data/5YRData
for t in b25079 b11001 b25010 b01001; do g acs22_$t.dat $T/acsdt5y2022-$t.dat; done
# --- ACS 2005-09 sequences 0010 (B01001) and 0033 (B11001); 0096/0100 already in raw/acs09 ---
R=https://www2.census.gov/programs-surveys/acs/summary_file/2009/data/5_year_seq_by_state
dl(){ s=$1; D=$R/$s/All_Geographies_Not_Tracts_Block_Groups
  ab=$($U $D/ | grep -oE 'g20095[a-z]{2}\.txt' | head -1 | sed 's/g20095//;s/\.txt//'); [ -z "$ab" ] && { echo "FAIL $s"; return; }
  for q in 0010 0033; do [ -s acs09/${ab}_$q.zip ] || $U -o acs09/${ab}_$q.zip $D/20095$ab${q}000.zip; done; echo "OK $s $ab"; }
export -f dl; export U R
grep -v PuertoRico ../raw/acs09/states.txt | xargs -P 8 -I{} bash -c 'dl {}' > acs09/dl.log 2>&1
log acs09 acs09 "$R/<State>/All_Geographies_Not_Tracts_Block_Groups/20095<st>{0010,0033}000.zip"

# --- QCEW annual (placebo 2002->06, yoy sector checks 2008/09) ---
for y in 2002 2006 2008 2009; do g qcew_$y.zip https://data.bls.gov/cew/data/files/$y/csv/${y}_annual_singlefile.zip; done
# --- QCEW quarterly 2006-2012: keep only county private totals (own 5, agglvl 71, industry 10) ---
for y in 2006 2007 2008 2009 2010 2011 2012; do
  out=qcewq/q${y}_county_private.csv
  if [ ! -s $out ]; then
    $U -o qcewq/tmp_$y.zip https://data.bls.gov/cew/data/files/$y/csv/${y}_qtrly_singlefile.zip
    python3 - "$y" <<'EOF'
import sys, zipfile, pandas as pd
y = sys.argv[1]; z = zipfile.ZipFile(f"qcewq/tmp_{y}.zip"); fn = z.namelist()[0]
it = pd.read_csv(z.open(fn), dtype=str, chunksize=2_000_000,
                 usecols=["area_fips", "own_code", "industry_code", "agglvl_code", "year", "qtr", "disclosure_code", "month1_emplvl", "month2_emplvl", "month3_emplvl"])
pd.concat([c[(c.agglvl_code == "71") & (c.own_code == "5") & (c.industry_code == "10")] for c in it]).to_csv(f"qcewq/q{y}_county_private.csv", index=False)
EOF
    rm -f qcewq/tmp_$y.zip
  fi
  log $out $out https://data.bls.gov/cew/data/files/$y/csv/${y}_qtrly_singlefile.zip
done
echo ALLDONE

# --- ACS 2011-15 B25003 (sequence 0103, start position 11; from ACS_5yr_Seq_Table_Number_Lookup.txt 2015) ---
mkdir -p acs15
R15=https://www2.census.gov/programs-surveys/acs/summary_file/2015/data/5_year_seq_by_state
dl15(){ s=$1; D=$R15/$s/All_Geographies_Not_Tracts_Block_Groups
  ab=$($U $D/ | grep -oE 'g20155[a-z]{2}\.csv' | head -1 | sed 's/g20155//;s/\.csv//'); [ -z "$ab" ] && { echo "FAIL $s"; return; }
  [ -s acs15/g20155$ab.csv ] || $U -o acs15/g20155$ab.csv $D/g20155$ab.csv
  [ -s acs15/${ab}_0103.zip ] || $U -o acs15/${ab}_0103.zip $D/20155${ab}0103000.zip; echo "OK $s $ab"; }
export -f dl15; export R15 U
grep -v PuertoRico ../raw/acs09/states.txt | xargs -P 8 -I{} bash -c 'dl15 {}' > acs15/dl.log 2>&1
log acs15 acs15 "$R15/<State>/All_Geographies_Not_Tracts_Block_Groups/20155<st>0103000.zip"
curl -sL -A Mozilla/5.0 -o raw2/cbsa_2007_list3.xls https://www2.census.gov/programs-surveys/metro-micro/geographies/reference-files/2007/historical-delineation-files/list3.xls  # 2007 (Nov) CBSA delineation
curl -sL -A Mozilla/5.0 -o raw2/ct_cou_to_cousub_crosswalk.txt https://www2.census.gov/geo/docs/reference/ct_change/ct_cou_to_cousub_crosswalk.txt
