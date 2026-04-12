const fs = require("fs");

const args = process.argv.slice(2);

const showAll = args.includes("-a");

const dir = args.find(a => !a.startsWith("-")) || ".";

let files = fs.readdirSync(dir);

if (!showAll) {
  files = files.filter(f => !f.startsWith("."));
}

files.forEach(f => console.log(f));