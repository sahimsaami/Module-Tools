const fs = require("fs");
const glob = require("glob");

const args = process.argv.slice(2);

const hasL = args.includes("-l");
const hasW = args.includes("-w");
const hasC = args.includes("-c");

const filesInput = args.filter(a => !a.startsWith("-"));
const files = filesInput.flatMap(f => glob.sync(f));

for (const file of files) {
  const text = fs.readFileSync(file, "utf8");

  const lines = text.split("\n").length;
  const words = text.trim().split(/\s+/).filter(Boolean).length;
  const chars = text.length;

  if (hasL) {
    console.log(lines, file);
  } else if (hasW) {
    console.log(words, file);
  } else if (hasC) {
    console.log(chars, file);
  } else {
    console.log(lines, words, chars, file);
  }
}