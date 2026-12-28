# summary

One page linking all of the papers, with a short summary of each: <https://rohanshiloh.github.io/summary/>

Three looks (transit map, which opens by default, star atlas and journal) and a light, dark or auto theme, switched from the bar at the top.
Link straight to a look with `?look=atlas`, `?look=transit` or `?look=journal`.

To add or change a paper, edit `src/papers.py`, give it a position in `src/build.py` and a drawing in `src/motifs.py`, then:

```
cd ~/Code/summary && python3 src/build.py
```

That rewrites `index.html`, which is self-contained. No packages are needed. The fonts in `fonts/` are open source (SIL Open Font License).

rohanshiloh@outlook.com
