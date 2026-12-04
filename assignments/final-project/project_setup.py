"""Mesh and boundary tags for the Window Design project."""

import numpy as np
from dolfinx import mesh
from mpi4py import MPI


def glass_mesh(nx=120, ny=12):
    """Window mesh: layers are tagged 1, 2, and 3 from outdoors to indoors."""
    if ny % 3:
        raise ValueError("Use ny divisible by 3 to align the mesh with the layers.")
    domain = mesh.create_rectangle(MPI.COMM_WORLD, [(0.0, 0.0), (0.275, 3.0)],
                                   [nx, ny], cell_type=mesh.CellType.triangle)
    tdim = domain.topology.dim
    cells = np.arange(domain.topology.index_map(tdim).size_local, dtype=np.int32)
    midpoints = mesh.compute_midpoints(domain, tdim, cells)
    bands = np.floor(midpoints[:, 1]).astype(np.int32) + 1
    region_tags = mesh.meshtags(domain, tdim, cells, bands)

    faces = mesh.locate_entities_boundary(
        domain, tdim - 1, lambda x: np.isclose(x[1], 0.0) | np.isclose(x[1], 3.0),
    )
    faces.sort()
    y = mesh.compute_midpoints(domain, tdim - 1, faces)[:, 1]
    # Boundary tags: 1 for the outdoor face and 2 for the indoor face.
    face_ids = np.where(y < 1.5, 1, 2).astype(np.int32)
    face_tags = mesh.meshtags(domain, tdim - 1, faces, face_ids)
    return domain, region_tags, face_tags
