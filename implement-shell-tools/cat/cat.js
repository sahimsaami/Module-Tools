const fs = require("fs");
const glob = require("glob");

const args = process.argv.slice(2);

const flags = args.filter(a => a.startsWith("-"));
const filesInput = args.filter(a => !a.startsWith("-"));

const useB = flags.includes("-b");
const useN = flags.includes("-n") && !useB;

const files = filesInput
  .flatMap(f => glob.sync(f))
  .sort();

let count = 1;

for (const file of files) {
  const lines = fs.readFileSync(file, "utf8").split("\n");

  for (const line of lines) {
    if (useB) {
      if (line.trim() !== "") {
        console.log(`${count}\t${line}`);
        count++;
      } else {
        console.log("");
      }
    } else if (useN) {
      console.log(`${count}\t${line}`);
      count++;
    } else {
      console.log(line);
    }
  }
}
