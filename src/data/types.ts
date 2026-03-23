export interface Perfume {
  id: number;
  name: string;
  brand: string;
  notes: {
    top: string;
    mid: string;
    base: string;
  };
  priceRange: string;
  genderLean: string;
  emotion: string;
  aesthetic: string;
  colors: string;
  description: string;
  vibeText: string;
  seasons: string[];
  moods: string[];
  occasions: string[];
  intensities: string[];
}

export interface OccasionDef {
  label: string;
  subtitle: string;
}

export interface MoodDef {
  label: string;
  subtitle: string;
  gradient: string;
  occasions: Record<string, OccasionDef>;
}

export interface IntensityDef {
  id: string;
  label: string;
  subtitle: string;
}

export interface TreeDef {
  moods: Record<string, MoodDef>;
  intensities: IntensityDef[];
}

export type Step = "mood" | "occasion" | "intensity" | "results";
