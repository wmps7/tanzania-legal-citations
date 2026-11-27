# Tanzania Legal Citations

A dependency-free Python tool for extracting common Tanzanian statute citations, neutral case citations, Government Notices and Act numbers from UTF-8 text.

```sh
python citations.py manuscript.txt
python -m unittest -v
```

Every extraction is marked unverified. The tool does not decide whether a case or statute exists, is current or supports a statement. Review text spans manually. The patterns support common forms and do not yet cover all citation conventions.

See the [research skill](https://github.com/wmps7/legal-research-register/blob/main/skills/tanzanian-legal-research/SKILL.md) for manual verification. Inspired by the need for local legal citation tools alongside international projects such as [eyecite](https://github.com/freelawproject/eyecite); no upstream code copied.

MIT licence.