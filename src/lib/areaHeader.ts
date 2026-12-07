/** A place the map header can name. `label` is the on-screen form, `name` is spoken. */
export interface AreaHeadingPlace {
  id: string;
  name: string;
  label: string;
}

export interface AreaHeading {
  /** Where the player is standing, in the header's display form. */
  currentLabel: string;
  /** A different area being inspected, or null when the header is just "here". */
  destinationLabel: string | null;
  /** Spoken form, e.g. "In The Bronx" or "In The Bronx, viewing Manhattan". */
  ariaLabel: string;
}

/**
 * Breadcrumb under the map.
 * Nothing else selected, or the selection is the current area: just that area.
 * A different area: keep the current one and append the selection.
 */
export function areaHeading(current: AreaHeadingPlace, viewed: AreaHeadingPlace | null): AreaHeading {
  if (viewed == null || viewed.id === current.id) {
    return {
      currentLabel: current.label,
      destinationLabel: null,
      ariaLabel: `In ${current.name}`
    };
  }
  return {
    currentLabel: current.label,
    destinationLabel: viewed.label,
    ariaLabel: `In ${current.name}, viewing ${viewed.name}`
  };
}
