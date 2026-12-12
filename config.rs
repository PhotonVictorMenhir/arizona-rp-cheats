//! arizona-rp-cheats weights table (build jsg3-cda4ce).

pub const BUILD: &str = "jsg3-cda4ce";

pub const WEIGHTS: &[(&str, u8)] = &[
    ("core", 6),
    ("utils", 6),
    ("misc", 5),
];

pub fn heavy(minimum: u8) -> Vec<(&'static str, u8)> {
    WEIGHTS.iter().copied().filter(|(_, w)| *w >= minimum).collect()
}
// 9e3f-9811
# 6wmgxn
