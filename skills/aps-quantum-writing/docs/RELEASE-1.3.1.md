# APS Quantum Writing 1.3.1

Rectangular quantitative panels now keep all four thin axis spines, including data insets in a schematic. A series legend has its own placement rule. The complete frameless key goes in a clear area inside the data panel whenever it fits at final print size. If it would mask evidence or cannot fit at that size, it moves into clear space outside the axes and inside the exported figure. The manuscript caption remains below the artwork. [Plotting rules](../references/figure-style.md#data-frames-and-legend-placement)

In 1.3.0 the gallery helper and the Floquet inset explicitly hid the top and right spines. The gallery now illustrates an interior key in the empirical-distribution panel on page 3. The Floquet example illustrates the other case. Its two oscillating traces leave too little room in the single-column inset for the complete key, which fits on its left. A small horizontal margin keeps the endpoint markers clear of the new frame. Both examples use the same placement helper. [Data gallery](../assets/data-figures/gallery.pdf) · [Floquet example](../assets/schematic-examples/README.md)

The release check inspected four vector edges on each of 31 data panels in the example PDFs. Nine of the ten series legends fit inside. The Floquet inset uses the exterior position. The six regression tests also exercise a free central gap, a full image, a wide key, protected uncertainty marks and a crowded layout that needs a legend row. [Regression tests](../tests/test_plot_layout.py) · [Validation record](../evidence/public-release-validation-1.3.1.json)

The earlier manuscript and REVTeX validation records retain their original dates. [Validation history](VALIDATION.md)
