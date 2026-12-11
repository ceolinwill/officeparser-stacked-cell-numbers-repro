import { fileURLToPath } from "node:url";
import { parseOffice } from "officeparser";

const pdf = fileURLToPath(new URL("./stacked-counts.pdf", import.meta.url));
const ast = await parseOffice(pdf);
const { value } = await ast.to("chunks", {
  chunksConfig: { splitBy: "page", strategy: "document-structure" },
});
console.log(value.map(({ text }) => text).join("\n"));

const table = ast.content[0].children.find(({ type }) => type === "table");
const countCell = table.children[1].children[1];
console.log("Cell:", JSON.stringify(countCell.text));
console.log(
  "Runs:",
  countCell.children[0].children.map(({ text, bounds }) => [text, bounds?.baseline]),
);
