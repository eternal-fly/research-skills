# Geometry as a physical argument

Use a structural view when a reader must know which sites, pathways, symmetries or boundaries enter a prediction. A useful drawing lets the reader anticipate what changes when you alter one physical ingredient. A detailed crystal can obscure that ingredient. A reduced model can also hide a crucial offset, broken bond or orbital. Choose the level that resolves the question.

[Plan the physical evidence and compute what is missing](mechanism-evidence.md#develop-the-evidence-the-argument-needs) within the study. Identify the geometric change that affects the prediction. Obtain the geometry and calculate the matched responses when the claim depends on this comparison. The examples below are optional.

## Relate a structural feature to the observed response

1. Name the unresolved step. For example, two branches move after a structural change. Could a change in connectivity explain the motion at fixed local matrix elements, or are the matrix elements themselves changing?
2. Locate the source for each structure, the basis, the periodic images and the Hamiltonian. Record the accession or file and frame, settings, units, phase, origin, site order and mapping to model indices. For a coarse-grained orbital, define how its center and active neighbors follow from the parent geometry.
3. If coordinates alone leave the mechanism open, derive the relevant edge classes or symmetry constraints, then look for a discriminating response in the current study. In the example above, compare the two graphs with common couplings, then vary the couplings on a fixed graph where physically meaningful. If the effect survives both changes, show the ambiguity. A change of basis alone must preserve the spectrum.
4. When needed for the current question and authorized, recover or calculate the missing comparison. Preserve the model, settings, raw outputs and mixed or negative results. Validate geometry against known distances, multiplicities or a symmetry operation and the computed response against a limiting case. State which inputs remain unavailable. An ideal model may test a stated mechanism on its own terms. Claims about a specific crystal require its own verified inputs.
5. Link the decisive geometry to the observable in a shared visual language. A cropped cluster, unit cell, side projection, path overlay or companion quantitative cut may do this. Use only the views that resolve ambiguity. A full dispersion adds little if the discriminating quantity is a local matrix element.

## Vector renderer

`scripts/structure_views.py` requires NumPy and Matplotlib. Supply each site once in its original order. Positions are Cartesian rows and lattice vectors are rows of a 3 by 3 matrix in the same units. `Structure.fractional(f, cell, names, pbc)` uses `f @ cell` without wrapping and needs a full-rank cell. Periodic directions refer to lattice vectors. For a finite cluster, use the Cartesian constructor, a zero cell if appropriate and three false periodicity flags.

`Bond(i, j, shift, role)` connects zero-based site `i` in cell `n` to site `j` in `n + shift`. Its directed displacement is `xyz[j] - xyz[i] + shift @ cell`. Supply one direction per geometric edge. Give separate physical terms on a shared edge distinct annotations or layers. If the basis is rewrapped as `xyz'[i] = xyz[i] + m[i] @ cell`, update each shift to `shift + m[i] - m[j]` to preserve the same neighbor. The renderer performs no image minimization or bond inference.

A runnable illustration of how to highlight the two distances in an alternating chain, with the scripts directory on the Python path:

```python
import matplotlib.pyplot as plt
from structure_views import Structure, Bond, draw_structure

model = Structure([[0, 0, 0], [0.38, 0, 0]],
                  [[1, 0, 0], [0, 0, 0], [0, 0, 0]],
                  ("site", "site"), (True, False, False))
links = [Bond(0, 1, role="short"), Bond(1, 0, (1, 0, 0), "long")]
fig, ax = plt.subplots(figsize=(86 / 25.4, 22 / 25.4))
points = draw_structure(
    ax, model, links, cells=[(n, 0, 0) for n in range(3)],
    radii=0.075, colors={"site": "#326885"}, pad=0.22,
    bond_styles={"short": {"color": "#A33D35", "lw": 2.0},
                 "long": {"color": "#3C5063", "lw": 1.1, "ls": "--"}})
for edge in links:
    a = points[edge.i, (0, 0, 0)]
    b = points[edge.j, edge.shift]
    ax.annotate(edge.role, ((a[0]+b[0])/2, (a[1]+b[1])/2),
                xytext=(0, 5), textcoords="offset points", ha="center", fontsize=8)
fig.savefig("chain.pdf")
plt.close(fig)
```

- `cells` and `keep(position, basis_index, cell_index)` define the display patch. Edges crossing its crop are omitted. Compute with the intended boundary conditions independently of this crop.
- `show_cell=(0, 1)` or `(0, 1, 2)` outlines vectors from the origin. `camera(azimuth, elevation)` uses degrees. At (0, 90) the viewer looks down from positive z, with x right and y up. Positive azimuth rotates screen right toward positive y. Returned site coordinates give screen x, screen y and depth toward the viewer.
- Colors and drawing radii can encode defined roles. Radii use Cartesian units. If enlarged or unequal to distinguish projected sites, explain this. `shade=False` produces flat vectors. Depth sorting approximates occlusion. A bond hidden by overlapping markers may disappear. Inspect collisions at print size and rotate or add another view where essential.
- For a verified ASE object use `Structure.from_ase(atoms)`. For an authorized, trusted local file use `read_structure(path, frame=0)` with optional ASE installed. Supported readers cover CIF, XYZ via extxyz, extxyz and VASP POSCAR/CONTCAR or .vasp. The adapter takes positions in angstroms without additional wrapping and preserves the returned ASE order. Check symmetry expansion, origin, composition, occupancy, slab periodicity and cell against the original record before assigning edges. Plain XYZ generally lacks lattice metadata. Mixed or partial occupancies exposed by ASE require an explicit physical choice first. File import alone cannot validate a structure.

## Worked calculation and example caption

Run `python scripts/demo_structure.py --out <directory>` from the package root to generate `structure.pdf` and `structure.png` at 179.25 by 87 mm. This self-contained ideal model asks what registry alone changes when hopping is restricted to vertical interlayer pairs. It uses no material fit, crystallographic input or measured data.

In units of nearest-neighbor distance \(a\), the two primitive translations are \((\pm\sqrt{3}/2,3/2,0)\). The lower basis is \((0,0,0),(0,1,0)\). The upper basis is translated by \((0,0,2.1)\) for AA and \((0,1,2.1)\) for AB. Periodicity is in-plane only. Each site has three in-plane neighbors. AA couples both sublattices vertically, AB only one pair per cell. The geometry and four-orbital Bloch Hamiltonian use the same edge list. For each edge the code adds \(-t_{ij}\exp(i\mathbf{k}\cdot\mathbf{d}_{ij})\) and its Hermitian conjugate. Onsite energies, skew hopping and interactions vanish. Spacing illustrates the layers and does not set the hopping strength.

Sample caption for this calculation only:

> Registry determines which states couple at \(K\) in an ideal bilayer. Oblique and normal views show (a) AA and (b) AB stacking. Solid bonds carry in-plane hopping \(t\), dashed red bonds carry \(t_\perp\), and the gray rhombus marks a primitive cell. The top view uses smaller upper-layer markers to expose coincident sites. The right panels compare \(t_\perp=t/4\) with decoupled layers along \(k_y=0\) about \(K_x=4\pi/(3\sqrt{3}a)\), where \(a\) is the in-plane bond length. At \(K\), AA gives two doublets at \(\pm t_\perp\), while AB retains two zero-energy states on the vertically unpaired sites.

The cut spans 601 points with \(-0.285\le (k_x-K_x)a\le0.285\). The AA doublets at a single momentum do not establish a global gap. `tests/test_structure_views.py` compares all four computed eigenvalues with independent closed forms along the full cut. The transferable choice is to derive a change in the observable from the depicted physical ingredient. The panel count, colors, model, camera and observable are specific to this demonstration.
