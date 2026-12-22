#!/bin/bash
# Fetch every public source file the trimmed homeownership build needs. Usage: 00_download.sh RAW_DIR
HERE="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$1/acs09" "$1/sf1" "$1/bea" "$1/gaz" && cd "$1" || exit 1
S=https://www2.census.gov/programs-surveys; E=https://ers.usda.gov; N=https://nercrd.psu.edu/wp-content/uploads/2026/03
get(){ [ -s "$1" ] || curl -sfL --retry 4 -m 900 -o "$1" "$2" || echo "FAIL $1 $2"; }
export -f get
{
echo "cbp07co.zip $S/cbp/datasets/2007/cbp07co.zip"
echo "susb_county_totals_2008.xls $S/susb/tables/2008/county_totals_2008.xls"
echo "co-est00int-tot.csv $S/popest/datasets/2000-2010/intercensal/county/co-est00int-tot.csv"
echo "co-est00int-agesex-5yr.csv $S/popest/datasets/2000-2010/intercensal/county/co-est00int-agesex-5yr.csv"
echo "cc-est2022-agesex-all.csv $S/popest/datasets/2020-2022/counties/asrh/cc-est2022-agesex-all.csv"
echo "gaz2010.zip https://www2.census.gov/geo/docs/maps-data/data/gazetteer/Gaz_counties_national.zip"
echo "cbsa_2007_list3.xls $S/metro-micro/geographies/reference-files/2007/historical-delineation-files/list3.xls"
echo "rucc2003.xls $E/media/5770/2003-rural-urban-continuum-codes.xls"
echo "ers_education.csv $E/media/5495/educational-attainment-for-adults-age-25-and-older-for-the-united-states-states-and-counties-1970-2023.csv"
echo "fhfa_hpi_at_county.xlsx https://www.fhfa.gov/hpi/download/annual/hpi_at_county.xlsx"
echo "bea/CAINC4.zip https://apps.bea.gov/regional/zip/CAINC4.zip"
for f in usgeo us00001 us00037; do echo "sf1/${f}_uf1.zip https://www2.census.gov/census_2000/datasets/Summary_File_1/0Final_National/${f}_uf1.zip"; done
for t in b25003 b01001 b01002 b25007; do echo "acs22_$t.dat $S/acs/summary_file/2022/table-based-SF/data/5YRData/acsdt5y2022-$t.dat"; done
echo "soccap_1990_1997_2005.xlsx $N/SocCapVariables.1990.1997.2005.checked.xlsx"
echo "soccap_97_05_09.xlsx $N/social_capital.97-05-09.updated8.28.17.checked.xlsx"
echo "soccap_dictionary.pdf $N/Data-dictionary-social-capital-variables.checked.pdf"
while read st ab; do B=$S/acs/summary_file/2009/data/5_year_seq_by_state/$st/All_Geographies_Not_Tracts_Block_Groups
 echo "acs09/g_$ab.txt $B/g20095$ab.txt"; for q in 0010 0011 0096; do echo "acs09/${ab}_$q.zip $B/20095${ab}${q}000.zip"; done; done < "$HERE/states.txt"
} | xargs -P 8 -L 1 bash -c 'get "$0" "$1"'
for f in usgeo us00001 us00037; do unzip -oq "sf1/${f}_uf1.zip" -d sf1; done
unzip -oq gaz2010.zip -d gaz
