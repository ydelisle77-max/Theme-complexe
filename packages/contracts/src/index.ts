export type TimeAccuracy = "exact" | "approximate" | "unknown";
export type HouseSystem = "placidus" | "whole_sign" | "equal";
export type MajorAspect = "conjunction" | "opposition" | "trine" | "square" | "sextile";
export type AngularLine = "AC" | "DC" | "MC" | "IC";

export interface BirthData {
  local_datetime: string;
  timezone: string;
  utc_offset_minutes: number;
  latitude: number;
  longitude: number;
  time_accuracy: TimeAccuracy;
}

export interface CalculationEnvelope<T> {
  schema_version: "1.0";
  profile: "western-tropical-v1" | "pythagorean-fr-v1";
  engine_version: string;
  result: T;
  warnings: readonly string[];
}

export interface Reduction { value: number; reductions: readonly number[] }
export interface NameNumber extends Reduction { letters: string; letter_values: readonly number[] }
export interface NumerologyResult {
  normalized_name: string;
  life_path: Reduction;
  expression: NameNumber;
  soul_urge: NameNumber;
  personality: NameNumber;
  personal_year: Reduction & { year: number };
}

export interface PlanetPosition {
  longitude: number;
  latitude: number;
  distance_au: number;
  speed_longitude: number;
}
export interface Aspect { body_a: string; body_b: string; type: MajorAspect; orb: number; applying: boolean | null }
export interface AstrologyResult {
  julian_day_ut: number;
  zodiac: "tropical";
  positions: Readonly<Record<string, PlanetPosition>>;
  houses: { system: string; cusps: readonly number[]; ascendant: number; midheaven: number } | null;
  aspects: readonly Aspect[];
}

export interface AstrocartographyFeatureProperties { person: "A" | "B"; body: string; angle: AngularLine }
export interface GeoJsonLineFeature {
  type: "Feature";
  properties: AstrocartographyFeatureProperties;
  geometry: { type: "LineString" | "MultiLineString"; coordinates: readonly unknown[] };
}

export interface SynastryResult {
  person_a: AstrologyResult;
  person_b: AstrologyResult;
  cross_aspects: readonly Aspect[];
  house_overlays: readonly { owner: "A" | "B"; body: string; house: number }[];
  line_proximities: readonly { feature_a: string; feature_b: string; distance_km: number }[];
}
