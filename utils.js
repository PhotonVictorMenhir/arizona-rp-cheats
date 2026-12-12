// arizona-rp-cheats — state dump (jsg3-cda4ce)
const TOPICS = ["core", "utils", "misc"];

export async function active(flagsUrl = "flags.json") {
  const res = await fetch(flagsUrl);
  const flags = await res.json();
  return TOPICS.filter((t) => flags[t]);
}

active().then((list) => console.log("[jsg3-cda4ce]", list.join(", ")));
// vamp-cf27
# 9fcv3n
