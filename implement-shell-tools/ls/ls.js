
const fs = require("fs");

const args = process.argv.slice(2);

const showAll = args.includes("-a");

const folder = args.find(a => !a.startsWith("-")) || ".";

let files = fs.readdirSync(folder);
files.sort();

if (!showAll) {
  files = files.filter(file => !file.startsWith("."));
}

for (const file of files) {
  console.log(file);
}
