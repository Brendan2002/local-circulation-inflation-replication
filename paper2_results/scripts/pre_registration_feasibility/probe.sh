while read u; do c=$(curl -sL -A "Mozilla/5.0" -o /dev/null -r 0-2000 -w "%{http_code} %{size_download} %{content_type}" --max-time 40 "$u"); echo "$c $u"; done
