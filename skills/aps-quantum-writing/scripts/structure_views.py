"""Orthographic crystal and lattice drawings from explicit positions and bonds.

Cartesian lengths use a single unit. Each cell vector is one ROW of the cell.
No minimum-image substitution, inferred connectivity, chemistry or symmetry.
"""
from dataclasses import dataclass
from itertools import product
from pathlib import Path

import numpy as np
from matplotlib.colors import to_rgb
from matplotlib.patches import Circle


def _triplet(values):
    v = tuple(values)
    if len(v) != 3 or any(isinstance(i, (bool, np.bool_)) or
                         not isinstance(i, (int, np.integer)) for i in v):
        raise ValueError("An image translation requires three integer indices.")
    return tuple(map(int, v))


@dataclass(frozen=True)
class Bond:
    """Connect i in cell n to j in cell n+shift. Supply one direction per edge."""
    i: int
    j: int
    shift: tuple = (0, 0, 0)
    role: str = "bond"

    def __post_init__(self):
        for index in (self.i, self.j):
            if not isinstance(index, (int, np.integer)) or isinstance(index, (bool, np.bool_)):
                raise ValueError("Bond indices must be integers.")
        if not isinstance(self.role, str) or not self.role.strip():
            raise ValueError("Label each bond role.")
        object.__setattr__(self, "shift", _triplet(self.shift))


@dataclass(frozen=True)
class Structure:
    """A basis of sites. names maps each row to a species or defined drawing role."""
    xyz: np.ndarray
    cell: np.ndarray
    names: tuple
    pbc: tuple

    def __post_init__(self):
        xyz, cell = (np.array(v, dtype=float, copy=True) for v in (self.xyz, self.cell))
        names, pbc = tuple(self.names), tuple(self.pbc)
        if xyz.shape != (len(names), 3) or not names or not np.isfinite(xyz).all():
            raise ValueError("Need a finite Cartesian row and a name for every site.")
        if cell.shape != (3, 3) or not np.isfinite(cell).all():
            raise ValueError("Need a finite 3 by 3 cell matrix.")
        if len(pbc) != 3 or not all(isinstance(x, (bool, np.bool_)) for x in pbc):
            raise ValueError("Specify three boolean periodicity flags.")
        if any(pbc) and np.linalg.matrix_rank(cell[np.asarray(pbc)]) != sum(pbc):
            raise ValueError("Periodic translation vectors must be independent.")
        if not all(isinstance(n, str) and n.strip() for n in names):
            raise ValueError("Each site must have a nonempty role or species label.")
        xyz.flags.writeable = cell.flags.writeable = False
        for k, v in (("xyz", xyz), ("cell", cell), ("names", names), ("pbc", pbc)):
            object.__setattr__(self, k, v)

    @classmethod
    def fractional(cls, fractions, cell, names, pbc):
        """Convert to Cartesian without wrapping sites or reducing the cell."""
        cell = np.asarray(cell, float)
        if cell.shape != (3, 3) or not np.isfinite(cell).all() or np.linalg.matrix_rank(cell) < 3:
            raise ValueError("A full-rank cell is required for three fractional coordinates.")
        return cls(np.asarray(fractions, float) @ cell, cell, names, pbc)

    @classmethod
    def from_ase(cls, atoms, *, names=None):
        """Accept one verified ASE Atoms object in angstroms, retaining row order."""
        for occ in atoms.info.get("occupancy", {}).values():
            if len(occ) != 1 or not np.isclose(next(iter(occ.values())), 1, atol=1e-8, rtol=0):
                raise ValueError("Resolve mixed or partial occupancy before rendering.")
        labels = atoms.get_chemical_symbols() if names is None else names
        return cls(atoms.get_positions(wrap=False), atoms.cell.array, labels, atoms.pbc)

    def translation(self, shift):
        shift = _triplet(shift)
        if any(v and not pb for v, pb in zip(shift, self.pbc)):
            raise ValueError("An image lies along a nonperiodic direction.")
        return np.asarray(shift) @ self.cell

    def displacement(self, edge):
        """Directed Cartesian bond vector including its lattice translation."""
        if not (0 <= edge.i < len(self.xyz) and 0 <= edge.j < len(self.xyz)):
            raise ValueError("Bond endpoint is not in the basis.")
        d = self.xyz[edge.j] - self.xyz[edge.i] + self.translation(edge.shift)
        if np.linalg.norm(d) == 0:
            raise ValueError("A zero-length bond is ambiguous.")
        return d


def read_structure(path, *, frame=0, names=None):
    """Read one authorized local CIF, XYZ, extxyz or VASP structure via optional ASE."""
    if "://" in str(path) or str(path).startswith(("//", "\\\\")):
        raise ValueError("Use a local path rather than a URL or UNC path.")
    path = Path(path).resolve(strict=True)
    formats = {".cif": "cif", ".xyz": "extxyz", ".extxyz": "extxyz", ".vasp": "vasp"}
    fmt = "vasp" if path.name in ("POSCAR", "CONTCAR") else formats.get(path.suffix.lower())
    if not path.is_file() or not fmt or type(frame) is not int:
        raise ValueError("Specify a supported local structure file and integer frame.")
    try:
        from ase.io import read
    except ImportError as exc:
        raise ImportError("Install ASE to read files, or supply verified Cartesian arrays.") from exc
    with path.open("rb" if fmt == "cif" else "r") as stream:
        atoms = read(stream, format=fmt, index=frame)
    return Structure.from_ase(atoms, names=names)


def expand(model, bonds, cells=((0, 0, 0),), *, keep=None):
    """Build the finite display patch. Omit edges with an endpoint outside the patch.

    Site keys are (basis_index, (cell_i, cell_j, cell_k)). A display crop is
    not an instruction to change the boundary conditions of the calculation.
    """
    cells = tuple(dict.fromkeys(_triplet(c) for c in cells))
    bonds = tuple(bonds)
    sites, links, known = {}, [], set()
    for bond in bonds:
        model.displacement(bond)
        key = (bond.i, bond.j, bond.shift)
        rev = (bond.j, bond.i, tuple(-v for v in bond.shift))
        if key in known or rev in known:
            raise ValueError("Repeated geometric edge. Supply one direction only.")
        known.add(key)
    for c in cells:
        for i, pt in enumerate(model.xyz + model.translation(c)):
            if keep is None or keep(pt, i, c):
                sites[i, c] = pt
    if not sites:
        raise ValueError("The selected patch contains no sites.")
    for c, edge in product(cells, bonds):
        u = (edge.i, c)
        v = (edge.j, tuple(a + b for a, b in zip(c, edge.shift)))
        if u in sites and v in sites:
            links.append((u, v, edge.role))
    return sites, links


def camera(azimuth=0, elevation=90):
    """Return a right-handed basis. At (0,90), x is right and y is up.

    Screen right rotates in the xy plane from +x toward +y. Elevation
    spans a horizontal sightline (0 degrees) to a view from +z (90).
    Apply points @ camera(...).T to get (right, up, depth toward viewer).
    """
    if not np.isfinite([azimuth, elevation]).all() or not -90 <= elevation <= 90:
        raise ValueError("Specify finite angles and elevation in [-90,90] degrees.")
    az, el = np.deg2rad([azimuth, elevation])
    right = [np.cos(az), np.sin(az), 0]
    up = [-np.sin(az)*np.sin(el), np.cos(az)*np.sin(el), np.cos(el)]
    matrix = np.asarray([right, up, np.cross(right, up)])
    matrix[np.abs(matrix) < 1e-15] = 0.  # Exact axial views do not reorder coplanar sites.
    return matrix


def _sphere(ax, x, y, r, color, depth, shade):
    """Nested vector disks for directional lighting, with an unshaded option."""
    base = np.asarray(to_rgb(color))
    ax.add_patch(Circle((x, y), r, facecolor=base*(.65 if shade else 1.),
                        edgecolor=base*.52, linewidth=.48, zorder=depth))
    if shade:
        for t in np.linspace(.05, .93, 12):
            light = .88 + .15*t
            highlight = .76*t**3
            fc = np.clip((1-highlight)*base*light+highlight, 0, 1)
            ax.add_patch(Circle((x-.39*r*t, y+.42*r*t), r*(1-t),
                                fc=fc, ec="none", zorder=depth))


def draw_structure(ax, model, bonds, *, cells=((0, 0, 0),), keep=None,
                   azimuth=0, elevation=90, colors, radii=.18,
                   bond_styles=None, show_cell=(), shade=True, pad=.12):
    """Draw one orthographic view. Return projected (x, y, depth) by site key.

    radii has Cartesian units and can be a scalar or a mapping by name.
    bond_styles maps roles to Line2D keyword dictionaries. show_cell selects
    two or three cell-vector indices to outline at the origin. Set custom
    axis limits afterwards for matching views. No chemical inference is made.
    """
    sites, links = expand(model, bonds, cells, keep=keep)
    rot = camera(azimuth, elevation)
    projected = {k: rot @ v for k, v in sites.items()}
    styles = {} if bond_styles is None else bond_styles
    extents = []
    ax.set_aspect("equal", adjustable="box")
    ax.set_axis_off()
    dims = tuple(show_cell)
    if dims:
        if (any(type(i) is not int for i in dims) or len(set(dims)) != len(dims)
                or len(dims) not in (2, 3) or not set(dims) <= {0,1,2}):
            raise ValueError("Outline two or three distinct cell vectors.")
        vectors = model.cell[list(dims)] @ rot.T
        if np.linalg.matrix_rank(vectors) < len(dims):
            raise ValueError("The selected cell vectors are dependent.")
        for corner in product((0, 1), repeat=len(dims)):
            start = np.asarray(corner) @ vectors
            extents.append(start[:2])
            for i, flag in enumerate(corner):
                if not flag:
                    end = start + vectors[i]
                    ax.plot(*np.asarray([start[:2], end[:2]]).T, color="#495362",
                            linestyle=(0,(3,2)), linewidth=.90, zorder=-1)
    if pad < 0 or not np.isfinite(pad):
        raise ValueError("Panel padding must be finite and nonnegative.")
    # Half bonds end behind their own site. Sort all primitives from far to
    # near. Interpenetration and eclipsed sites still require a second view.
    items = []
    def radius(key):
        r = float(radii if np.isscalar(radii) else radii[model.names[key[0]]])
        if not (r > 0 and np.isfinite(r)):
            raise ValueError("Drawing radii must be positive and finite.")
        return r
    for u, v, role in links:
        a, b = projected[u], projected[v]
        kw = dict(color="#728298", lw=1.)
        if role in styles:
            kw = dict(styles[role])
            if not any(k in kw for k in ("color","c")):
                kw["color"] = "#728298"
            if "zorder" in kw:
                raise ValueError("This renderer sets zorder from physical depth.")
        length = np.linalg.norm(a[:2] - b[:2])
        if length <= radius(u) + radius(v):
            continue
        if "ls" in kw or "linestyle" in kw:
            # Clip continuous dash patterns at the two projected site rims.
            unit = (b-a)/length
            a, b = a+radius(u)*unit, b-radius(v)*unit
            items.append(((a[2]+b[2])/2, 0, (a, b, kw)))
        else:
            middle = (a+b)/2
            for endpoint in (a,b):
                items.append((endpoint[2], 0, (endpoint, middle, kw)))
    for key, (x, y, z) in projected.items():
        role = model.names[key[0]]
        r = radius(key)
        extents.extend(((x-r,y-r),(x+r,y+r)))
        items.append((z, 1, (x, y, r, colors[role])))
    for i, (_, is_site, args) in enumerate(sorted(items, key=lambda v: v[:2])):
        zorder = 1. + i/len(items)
        if is_site:
            _sphere(ax, *args, zorder, shade)
        else:
            a, b, kw = args
            ax.plot([a[0],b[0]], [a[1],b[1]], **kw, zorder=zorder)
    lo, hi = np.min(extents,axis=0) - pad, np.max(extents,axis=0) + pad
    ax.set_xlim(lo[0], hi[0])
    ax.set_ylim(lo[1], hi[1])
    return projected
