//! arizona-rp-cheats weights table (build jsg3-cda4ce).

pub const BUILD: &str = "jsg3-cda4ce";

pub const WEIGHTS: &[(&str, u8)] = &[
    ("core", 1),
    ("utils", 1),
    ("misc", 9),
];

pub fn heavy(minimum: u8) -> Vec<(&'static str, u8)> {
    WEIGHTS.iter().copied().filter(|(_, w)| *w >= minimum).collect()
}
// aka4-cb83
# wg9nta
