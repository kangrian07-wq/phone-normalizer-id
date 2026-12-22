# phone-normalizer-id

Normalize Indonesian mobile numbers to `+62...` format — the shapes people
actually type (`0812...`, `+62 812...`, `(0812) 3456-7890`) all become one
canonical form, ready for databases, CSV imports, or WhatsApp links.
Landlines and foreign numbers are rejected with a reason, never mangled.
Zero dependencies, runs fully offline.

## Try it in 1 minute

```bash
git clone https://github.com/kangrian07-wq/phone-normalizer-id
cd phone-normalizer-id
python3 phone_normalizer_id.py 0812-3456-7890 "+62 813 9876 5432"
# +6281234567890
# +6281398765432
python3 phone_normalizer_id.py --wa 0812-3456-7890
# https://wa.me/6281234567890
python3 phone_normalizer_id.py < examples/numbers.txt   # batch via stdin
```

Exit code is non-zero if any number was rejected, so it drops into scripts
and CI data checks. Invalid lines are reported on stderr with the reason.

## Tests

```bash
python3 -m unittest -v
```
