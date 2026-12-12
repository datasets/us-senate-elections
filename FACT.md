# Fact check: us-senate-elections

```sh
python3 scripts/build.py
cat data/close-races-by-year.csv
sort -t, -k13 -g data/senate-races.csv | head -4
```
