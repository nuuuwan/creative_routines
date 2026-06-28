"""RoutineVis – circular 24-hour routine visualiser.

Layout
------
  * Clock ring from R_INNER to R_OUTER (ring width ≈ 35% of radius).
  * Midnight at top, noon at bottom, clockwise.
  * One wedge cell per hour; cells are coloured by activity type.
  * Thicker white separators mark segment (activity) boundaries.
  * Labels radiate outward from the midpoint of each segment.
  * Title + subtitle placed in the upper-right of the figure.
  * If Routine.image_path is set the image is clipped to the inner circle.
"""

import math
from typing import List, Optional

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Wedge

from .Routine import Routine

# ---------------------------------------------------------------------------
# Colour palette – extend as needed
# ---------------------------------------------------------------------------
TYPE_COLORS: dict = {
    'sleep': '#ffffff',
    'leisure': '#F0A030',
    'deepwork': '#6fae72',
    'exercise': '#3bc3d8',
    'work': '#b7dec5',
    'food': '#E07060',
}
DEFAULT_COLOR = '#CCCCCC'
BG_COLOR = '#F2F2F2'

# ---------------------------------------------------------------------------
# Ring geometry
# ---------------------------------------------------------------------------
R_OUTER = 1.00  # outer radius of the ring
R_INNER = 0.62  # inner radius of the ring
R_LABEL = 1.22  # radial distance for label anchor
MARGIN = 1.80  # axis limits ± MARGIN


class RoutineVis:
    """Visualise one or more :class:`~routine.routine.Routine` objects."""

    def __init__(self, routines: List[Routine]) -> None:
        self.routines = routines

    # ------------------------------------------------------------------
    # Coordinate helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _hour_to_deg(hour: float) -> float:
        """Map hour 0–24 to matplotlib angle (°, CCW from +x-axis).

        Midnight (0 h)  →  90°  (top)
        Noon    (12 h)  → -90°  (bottom)
        """
        return 90.0 - (hour / 24.0) * 360.0

    @staticmethod
    def _deg_to_xy(deg: float, r: float):
        rad = math.radians(deg)
        return r * math.cos(rad), r * math.sin(rad)

    # ------------------------------------------------------------------
    # Single-routine renderer
    # ------------------------------------------------------------------

    def _draw_routine(self, ax, routine: Routine) -> None:

        # ---- build hour → RoutineItem mapping -------------------------
        hour_to_item: dict = {}
        for item in routine.items:
            h = int(item.start)
            while h < int(item.end):
                hour_to_item[h % 24] = item
                h += 1

        # ---- draw one wedge per hour ----------------------------------
        for h in range(24):
            theta2 = self._hour_to_deg(h)  # start of hour (larger angle)
            theta1 = self._hour_to_deg(h + 1)  # end   of hour (smaller angle)
            item = hour_to_item.get(h)
            color = (
                TYPE_COLORS.get(item.type, DEFAULT_COLOR)
                if item
                else DEFAULT_COLOR
            )
            wedge = Wedge(
                center=(0, 0),
                r=R_OUTER,
                theta1=theta1,
                theta2=theta2,
                width=R_OUTER - R_INNER,
                facecolor=color,
                edgecolor='white',
                linewidth=0.8,
                zorder=2,
            )
            ax.add_patch(wedge)

        # ---- thicker white lines at segment boundaries ---------------
        boundaries = set()
        for item in routine.items:
            boundaries.add(item.start)
            boundaries.add(item.end)
        for b in boundaries:
            angle_rad = math.radians(self._hour_to_deg(b))
            x1, y1 = R_INNER * math.cos(angle_rad), R_INNER * math.sin(
                angle_rad
            )
            x2, y2 = R_OUTER * math.cos(angle_rad), R_OUTER * math.sin(
                angle_rad
            )
            ax.plot([x1, x2], [y1, y2], color='white', lw=2.0, zorder=3)

        # ---- labels for each segment ---------------------------------
        for item in routine.items:
            duration = item.end - item.start
            if duration < 1:  # skip tiny slivers
                continue
            mid_hour = (item.start + item.end) / 2.0
            mid_deg = self._hour_to_deg(mid_hour)
            mid_rad = math.radians(mid_deg)
            cos_a, sin_a = math.cos(mid_rad), math.sin(mid_rad)

            # short radial connector line
            lx0, ly0 = (R_OUTER + 0.03) * cos_a, (R_OUTER + 0.03) * sin_a
            lx1, ly1 = (R_LABEL - 0.03) * cos_a, (R_LABEL - 0.03) * sin_a
            ax.plot([lx0, lx1], [ly0, ly1], color='#999999', lw=0.7, zorder=3)

            lx, ly = R_LABEL * cos_a, R_LABEL * sin_a
            ha = 'left' if cos_a >= 0 else 'right'
            va = 'center'
            if sin_a > 0.85:
                va = 'bottom'
            elif sin_a < -0.85:
                va = 'top'

            ax.text(
                lx,
                ly,
                item.details,
                ha=ha,
                va=va,
                fontsize=9,
                fontstyle='italic',
                color='#333333',
                zorder=5,
            )

        # ---- inner white circle (portrait area) ----------------------
        ax.add_patch(
            Circle(
                (0, 0),
                R_INNER - 0.01,
                facecolor='white',
                edgecolor='#CCCCCC',
                linewidth=1.0,
                zorder=4,
            )
        )

        # ---- optional portrait image ---------------------------------
        if routine.image_path:
            try:
                import matplotlib.image as mpimg

                img = mpimg.imread(routine.image_path)
                r_img = R_INNER * 0.95
                im_obj = ax.imshow(
                    img,
                    extent=[-r_img, r_img, -r_img, r_img],
                    zorder=5,
                    aspect='equal',
                )
                clip = Circle((0, 0), r_img, transform=ax.transData)
                im_obj.set_clip_path(clip)
            except Exception:
                pass  # image loading is best-effort

        # ---- hour tick marks on outer edge ---------------------------
        for h in range(24):
            angle_rad = math.radians(self._hour_to_deg(h))
            is_major = h % 6 == 0
            r1 = R_OUTER
            r2 = R_OUTER + (0.05 if is_major else 0.025)
            x1, y1 = r1 * math.cos(angle_rad), r1 * math.sin(angle_rad)
            x2, y2 = r2 * math.cos(angle_rad), r2 * math.sin(angle_rad)
            ax.plot(
                [x1, x2],
                [y1, y2],
                color='#888888',
                lw=(1.5 if is_major else 0.6),
                zorder=3,
            )

        # ---- title ---------------------------------------------------
        ax.text(
            0.98,
            0.98,
            routine.name,
            ha='right',
            va='top',
            fontsize=14,
            fontweight='bold',
            transform=ax.transAxes,
        )
        if routine.subtitle:
            ax.text(
                0.98,
                0.91,
                routine.subtitle,
                ha='right',
                va='top',
                fontsize=10,
                style='italic',
                color='#555555',
                transform=ax.transAxes,
            )

        ax.set_xlim(-MARGIN, MARGIN)
        ax.set_ylim(-MARGIN, MARGIN)
        ax.set_aspect('equal')
        ax.axis('off')
        ax.set_facecolor(BG_COLOR)

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def render(
        self,
        output_path: Optional[str] = None,
        figsize: tuple = (10, 10),
    ) -> None:
        """Render all routines and either save to *output_path* or show.

        Multiple routines are arranged in a grid.
        """
        n = len(self.routines)
        cols = math.ceil(math.sqrt(n))
        rows = math.ceil(n / cols)

        fig, axes = plt.subplots(rows, cols, figsize=figsize, squeeze=False)
        fig.patch.set_facecolor(BG_COLOR)

        axes_flat = axes.flatten()
        for i, routine in enumerate(self.routines):
            self._draw_routine(axes_flat[i], routine)
        for j in range(n, len(axes_flat)):
            axes_flat[j].axis('off')
            axes_flat[j].set_facecolor(BG_COLOR)

        plt.tight_layout(pad=0.5)

        if output_path:
            plt.savefig(
                output_path, dpi=150, bbox_inches='tight', facecolor=BG_COLOR
            )
            plt.close()
        else:
            plt.show()
