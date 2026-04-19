const fs = require("fs");
const glob = require("glob");

const args = process.argv.slice(2);

const hasN = args.includes("-n");
const hasB = args.includes("-b");

const files = args
  .filter(a => !a.startsWith("-"))
  .flatMap(f => glob.sync(f))
  .sort();

let lineNumber = 1;

for (const file of files) {
  const lines = fs.readFileSync(file, "utf8").split("\n");

  for (const line of lines) {
    if (hasB) {
      if (line.trim() !== "") {
        console.log(lineNumber + " " + line);
        lineNumber++;
      } else {
        console.log("");
      }
    } else if (hasN) {
      console.log(lineNumber + " " + line);
      lineNumber++;
    } else {
      console.log(line);
    }
  }
}